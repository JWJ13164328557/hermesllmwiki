#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PlantSciKB 每日文献流水线 —— 单一入口。

设计原则
--------
1. 一个入口：cron、手动、复现实验都调用本脚本。
2. 阶段可枚举：--list-stages 查看全部阶段；--only/--skip/--from 精确控制。
3. 失败可见：子进程非零退出不再被吞掉，最终以退出码反映。
4. 可观测：每次运行生成 logs/pipeline/<run_id>/ 下的 pipeline.log 与 summary.json。
5. 可重入：文件锁防止并发；--resume 从当日已成功阶段之后继续。
6. 可移植：所有路径由 kb_paths 解析（KB_BASE 环境变量优先）。

退出码
------
0  成功（允许 optional 阶段被跳过或软失败）
1  至少一个 required 阶段失败
2  参数错误或预检失败
3  已有实例在运行
"""
import argparse
import fcntl
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
from dataclasses import dataclass, field
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from kb_paths import (  # noqa: E402
    BASE, CONCEPTS_DIR, EVIDENCE_DIR, ENTITIES_DIR, RELATIONSHIPS_DIR,
    SYNTHESIS_DIR, HYPOTHESES_DIR, PROGRAMS_DIR, RAW_DIR, PDF_DIR,
    STATE_DIR, LOG_DIR, ensure_runtime_dirs, METHODS_DIR,
)
from text_utils import yaml_str  # noqa: E402

PYTHON = sys.executable or 'python3'
PDF_PYTHON = '/usr/bin/python3' if os.path.exists('/usr/bin/python3') else PYTHON
# 阶段脚本所在目录：优先用本流水线自身所在的 scripts/，
# 这样仓库可作为「纯代码」对任意 KB_BASE 运行；
# 若脚本被部署进知识库内（BASE/scripts），两者是同一目录，行为不变。
SCRIPTS = os.environ.get('KB_SCRIPTS') or SCRIPT_DIR
CONCEPTS_TOP = os.path.join(BASE, 'concepts')


# ────────────────────────────── 日志 ──────────────────────────────
class RunLogger:
    def __init__(self, run_dir):
        self.run_dir = run_dir
        self.log_fh = open(os.path.join(run_dir, 'pipeline.log'), 'a', encoding='utf-8')
        self.ev_fh = open(os.path.join(run_dir, 'events.jsonl'), 'a', encoding='utf-8')

    def _emit(self, msg, level='INFO', **extra):
        stamp = datetime.now().strftime('%H:%M:%S')
        line = '[%s] %s' % (stamp, msg)
        print(line, flush=True)
        self.log_fh.write(line + '\n')
        self.log_fh.flush()
        event = {'ts': datetime.now().isoformat(timespec='seconds'),
                 'level': level, 'msg': msg}
        event.update(extra)
        self.ev_fh.write(json.dumps(event, ensure_ascii=False) + '\n')
        self.ev_fh.flush()

    def info(self, msg, **kw):
        self._emit(msg, 'INFO', **kw)

    def warn(self, msg, **kw):
        self._emit(msg, 'WARN', **kw)

    def error(self, msg, **kw):
        self._emit(msg, 'ERROR', **kw)

    def close(self):
        for fh in (self.log_fh, self.ev_fh):
            try:
                fh.close()
            except Exception:
                pass


class StageFailure(RuntimeError):
    pass


# ────────────────────────────── 阶段定义 ──────────────────────────────
@dataclass
class Stage:
    key: str
    title: str
    func: object
    timeout: int = 600
    required: bool = True
    needs: tuple = ()
    default_enabled: bool = True
    when: object = None


@dataclass
class Context:
    args: object
    log: RunLogger
    run_id: str
    today: str
    state: dict = field(default_factory=dict)
    today_pages: list = field(default_factory=list)
    pre_pages: set = field(default_factory=set)
    stats: dict = field(default_factory=dict)
    temp_files: list = field(default_factory=list)
    has_new: bool = False

    def degrade(self, msg):
        """记录"跑完了但质量不达标"的情况，进 summary 而不是被静默吞掉。"""
        self.stats.setdefault('degraded', []).append(msg)
        self.log.warn('  ⚠ DEGRADED: %s' % msg)

    def script(self, name):
        return os.path.join(SCRIPTS, name)


# ────────────────────────────── 子进程 ──────────────────────────────
def run_cmd(ctx, key, cmd, timeout, cwd=BASE, check=True):
    """运行子进程；日志完整落盘，失败抛出 StageFailure。"""
    if isinstance(cmd, (list, tuple)):
        pretty = ' '.join(cmd)
        shell = False
    else:
        pretty = cmd
        shell = True
    ctx.log.info('  → %s' % pretty)
    out_path = os.path.join(ctx.log.run_dir, '%s.out' % key)
    started = time.time()
    try:
        proc = subprocess.run(
            cmd, shell=shell, cwd=cwd, timeout=timeout,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, errors='replace',
        )
    except subprocess.TimeoutExpired as exc:
        tail = (exc.stdout or '')
        if isinstance(tail, bytes):
            tail = tail.decode('utf-8', 'replace')
        with open(out_path, 'a', encoding='utf-8') as fh:
            fh.write(tail)
        raise StageFailure('timeout after %ss' % timeout)
    elapsed = time.time() - started
    with open(out_path, 'a', encoding='utf-8') as fh:
        fh.write(proc.stdout or '')
    tail = (proc.stdout or '').strip().splitlines()[-6:]
    for line in tail:
        ctx.log.info('    %s' % line[:220])
    if proc.returncode != 0 and check:
        raise StageFailure('exit code %d' % proc.returncode)
    ctx.log.info('  完成 (%.1fs, exit=%d)' % (elapsed, proc.returncode))
    return proc.returncode


def snapshot_pages():
    pages = set(glob.glob(os.path.join(CONCEPTS_DIR, '*.md')))
    pages |= set(glob.glob(os.path.join(CONCEPTS_TOP, 'daily-*.md')))
    return pages


def page_doi(path):
    try:
        head = open(path, encoding='utf-8', errors='ignore').read(3000)
    except Exception:
        return ''
    m = re.search(r'^doi:\s*[' + chr(34) + ']?\s*(10\.\d{4,}/[^\s' + chr(34) + '\n`]+)', head, re.M)
    return m.group(1).strip().rstrip('./') if m else ''


# ────────────────────────────── 阶段实现 ──────────────────────────────
def is_plant_content(text):
    try:
        from species_registry import CONTENT_SPECIES
    except Exception:
        CONTENT_SPECIES = ('plant', 'crop', 'leaf', 'root', 'flower', 'seed',
                           'rice', 'maize', 'wheat')
    t = (text or '').lower()
    return any(term in t for term in CONTENT_SPECIES)


def phase3_pubmed(ctx):
    timeout = ctx.args.phase3_timeout
    # 软预算 = 硬超时 - 120s：让 daily_update 自己收尾落盘并打印 PARTIAL/SUMMARY，
    # 而不是被 SIGKILL（线上 41/50 次被 300s 硬超时杀掉，输出只剩 "TIMEOUT"）。
    budget = max(60, timeout - 120)
    cmd = [PYTHON, '-u', ctx.script('daily_update.py'),
           '--days', str(ctx.args.lookback_days),
           '--max', str(ctx.args.max_papers),
           '--budget', str(budget), '--import']
    run_cmd(ctx, 'phase3_pubmed', cmd, timeout=timeout)


def phase3b_multisource(ctx):
    run_cmd(ctx, 'phase3b_multisource',
            [PYTHON, '-u', ctx.script('multi_source_search.py'),
             '--days', '365', '--max', '20',
             '--skip-s2', '--skip-web', '--skip-openalex'],
            timeout=900, check=False)
    import_multisource_candidates(ctx)


def import_multisource_candidates(ctx):
    candidates_file = ctx.script('multi_source_candidates.json')
    if not os.path.exists(candidates_file):
        ctx.log.warn('  多源检索无候选文件，跳过导入')
        return
    with open(candidates_file, encoding='utf-8') as fh:
        payload = json.load(fh)
    existing = {page_doi(p) for p in snapshot_pages()}
    existing.discard('')

    try:
        from theme_filter import is_relevant_plant_paper
    except Exception:
        is_relevant_plant_paper = None
    try:
        from jcr_whitelist import journal_in_jcr
    except Exception:
        journal_in_jcr = lambda name: False
    try:
        from purity_gate import classify as _purity
    except Exception:
        _purity = None

    imported = rejected = 0
    for paper in payload.get('candidates', []):
        doi = (paper.get('doi') or '').strip()
        if not doi or doi in existing:
            continue
        journal = paper.get('journal', '') or ''
        title = paper.get('title', '') or ''
        abstract = paper.get('abstract', '') or ''
        if not journal_in_jcr(journal):
            if is_relevant_plant_paper is not None:
                ok, why = is_relevant_plant_paper(title, abstract, journal)
                if not ok:
                    ctx.log.info('  ⛔ 主题过滤拒绝 (%s): %s' % (why[:24], title[:48]))
                    rejected += 1
                    continue
            elif not is_plant_content(title + ' ' + abstract):
                rejected += 1
                continue
            # 领域纯度闸门（研究对象判定）：非植物研究一律不导入
            if _purity is not None:
                verdict, preasons = _purity(title, abstract, journal, doi)
                if verdict == 'nonplant':
                    ctx.log.info('  ⛔ 纯度闸门拒收 (%s): %s'
                                 % (','.join(preasons[:2])[:24], title[:48]))
                    rejected += 1
                    continue
                if verdict == 'suspect':
                    ctx.log.warn('  ⚠ 纯度待审 (%s): %s'
                                 % (','.join(preasons[:2])[:24], title[:48]))
        slug = 'ms-' + re.sub(r'[^a-zA-Z0-9]+', '-', doi)[:60].strip('-')
        path = os.path.join(CONCEPTS_DIR, slug + '.md')
        if os.path.exists(path):
            continue
        authors = paper.get('authors') or []
        if authors and isinstance(authors[0], dict):
            authors = [a.get('name', '') for a in authors[:5]]
        year = paper.get('year', '')
        source = paper.get('source', 'unknown')
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write('---\n')
            fh.write('title: %s\n' % yaml_str(title))
            fh.write('created: %s\n' % ctx.today)
            fh.write('type: concept\ntags: [papers]\n')
            fh.write('doi: %s\n' % doi)
            fh.write('confidence: moderate\nsource: %s\n---\n\n' % source)
            fh.write('# %s\n\n' % title)
            fh.write('## 论文信息\n')
            fh.write('- **期刊**: %s (%s)\n' % (journal, year))
            fh.write('- **DOI**: [%s](https://doi.org/%s)\n' % (doi, doi))
            fh.write('- **作者**: %s\n' % (', '.join(authors[:5]) or '—'))
            fh.write('- **来源**: %s\n\n' % source)
            fh.write('## 摘要\n%s\n\n' % (abstract or '（摘要需从原文获取）'))
            fh.write('## 深度提炼\n\n**物种**: —\n**来源**: %s | DOI:%s\n' % (source, doi))
        existing.add(doi)
        imported += 1
    ctx.stats['multisource_imported'] = imported
    ctx.stats['multisource_rejected'] = rejected
    ctx.log.info('  多源导入 %d 篇（拒绝 %d，候选 %d）'
                 % (imported, rejected, payload.get('total', 0)))


def phase3c_journal(ctx):
    disabled = os.path.exists(os.path.join(BASE, '.phase3c_disable'))
    if disabled and not ctx.args.force_phase3c:
        raise SkipStage('存在 .phase3c_disable，已禁用（--force-phase3c 可强制）')
    run_cmd(ctx, 'phase3c_journal',
            [PYTHON, '-u', ctx.script('journal_focus_search.py'),
             '--core-only', '--days', str(ctx.args.lookback_days),
             '--max', '10', '--import'],
            timeout=2400)


def doi_slug(doi):
    """与 fetch_epmc_fulltext.doi_slug 保持一致（只做 '/'->'_'）。"""
    return doi.rstrip('./').replace('/', '_')


def text_coverage(dois, outdir=None):
    """返回"这些 DOI 中已有纯文本全文"的数量（覆盖率口径，不是增量口径）。

    2026-11-02 事故：阶段统计用"本次新增文件数"，当文件早已抓过时 delta=0，
    于是 40 篇全文在手却打印 "全文获取: 0/156" 并触发 DEGRADED——指标不可证伪。
    覆盖率必须直接按 DOI 查文件是否存在。
    """
    d = outdir or os.path.join(RAW_DIR, 'papers', 'fulltext')
    n = 0
    for doi in dois:
        p = os.path.join(d, doi_slug(doi) + '.txt')
        try:
            if os.path.getsize(p) > 0:
                n += 1
        except OSError:
            pass
    return n


def _pdf_snapshot():
    try:
        return set(n for n in os.listdir(PDF_DIR) if n.lower().endswith('.pdf'))
    except OSError:
        return set()


def _text_snapshot():
    """Europe PMC JATS 转写的全文（raw/papers/fulltext/*.txt）快照。"""
    d = os.path.join(RAW_DIR, 'papers', 'fulltext')
    try:
        return set(n for n in os.listdir(d) if n.endswith('.txt') and not n.startswith('_'))
    except OSError:
        return set()


def phase4_fulltext(ctx):
    dois = _today_dois(ctx)
    if not dois:
        raise SkipStage('今日无新增 DOI')
    tmp = os.path.join(BASE, '.phase4_today_dois.txt')
    with open(tmp, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(dois))
    ctx.temp_files.append(tmp)
    ctx.stats['pdf_candidates'] = len(dois)
    before = _pdf_snapshot()
    run_cmd(ctx, 'phase4_fulltext',
            [PDF_PYTHON, '-u', ctx.script('download_epmc.py'),
             '--from-file', tmp, '--outdir', os.path.join(RAW_DIR, 'papers', 'all_pdfs')],
            timeout=2400, check=False)
    gained = len(_pdf_snapshot() - before)
    ctx.stats['pdf_acquired'] = gained

    # 第二通道：Europe PMC JATS 全文 -> 纯文本。
    # 2026-11-02 线上实证：两个 PDF 端点对脚本请求均返回 403，PDF 成功率 0/37；
    # 同一天 fullTextXML 仍是 200。没有这一通道，整天只能产出摘要级页面。
    base = _text_snapshot()
    run_cmd(ctx, 'phase4_fulltext_xml',
            [PYTHON, '-u', ctx.script('fetch_epmc_fulltext.py'),
             '--from-file', tmp, '--outdir', os.path.join('raw', 'papers', 'fulltext')],
            timeout=1800, check=False)
    text_gained = len(_text_snapshot() - base)
    ctx.stats['fulltext_text_acquired'] = text_gained

    covered = text_coverage(dois)
    ctx.stats['fulltext_text_covered'] = covered
    ctx.stats['fulltext_acquired'] = covered
    ctx.log.info('  全文可用(XML): %d/%d；本次新增 PDF %d 篇、新增 XML %d 篇'
                 % (covered, len(dois), gained, text_gained))
    if covered == 0 and gained == 0:
        ctx.degrade('全文获取 0/%d（后续提炼将退化为摘要级或为空）' % len(dois))
    elif covered < len(dois):
        ctx.degrade('全文仅覆盖 %d/%d（其余为摘要级）' % (covered, len(dois)))


def phase4b_fallback(ctx):
    script = ctx.script('fill_missing_pdfs.py')
    if not os.path.exists(script):
        raise SkipStage('fill_missing_pdfs.py 未随公开仓库发布（非 OA 通道）')
    dois = _today_dois(ctx)
    if not dois:
        raise SkipStage('今日无新增 DOI')
    tmp = os.path.join(BASE, '.phase4_today_dois.txt')
    cmd = [PDF_PYTHON, '-u', script, '--from-file', tmp, '--workers', '4',
           '--skip-deep', '--outdir', os.path.join(RAW_DIR, 'papers', 'daily_new')]
    if ctx.args.allow_scihub:
        cmd.append('--scihub')
    run_cmd(ctx, 'phase4b_fallback', cmd, timeout=2400, check=False)


def phase4c_merge(ctx):
    daily_new = os.path.join(RAW_DIR, 'papers', 'daily_new')
    if not os.path.isdir(daily_new):
        raise SkipStage('无 daily_new 暂存目录')
    try:
        from download_epmc import is_plant_doi
    except Exception:
        is_plant_doi = lambda doi: True
    known = set()
    for name in os.listdir(PDF_DIR):
        m = re.search(r'(10\.\d{4,}[^\s/]+)', name)
        if m:
            known.add(m.group(1).replace('_', '/').rstrip('.').lower())
    moved = dropped = 0
    for name in os.listdir(daily_new):
        if not name.lower().endswith('.pdf'):
            continue
        src = os.path.join(daily_new, name)
        m = re.search(r'(10\.\d{4,}[^\s/]+)', name)
        if not m:
            continue
        doi = m.group(1).replace('_', '/').rstrip('.')
        if not is_plant_doi(doi):
            dropped += 1
            continue
        if doi.lower() in known:
            os.remove(src)
            continue
        shutil.move(src, os.path.join(PDF_DIR, name))
        known.add(doi.lower())
        moved += 1
    ctx.stats['pdf_merged'] = moved
    ctx.log.info('  daily_new 归并 %d 个，拦截非植物 %d 个' % (moved, dropped))


def phase5_deep_curate(ctx):
    dois = _today_dois(ctx)
    if not dois:
        raise SkipStage('今日无新增 DOI')
    tmp = os.path.join(BASE, '.temp_new_dois.txt')
    with open(tmp, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(dois))
    ctx.temp_files.append(tmp)
    run_cmd(ctx, 'phase5_deep_curate',
            [PDF_PYTHON, '-u', ctx.script('deep_curate_all.py'), '--dois', tmp],
            timeout=3600)
    curated = 0
    for path in ctx.today_pages:
        try:
            text = open(path, encoding='utf-8', errors='ignore').read()
        except Exception:
            continue
        if '**物种**:' in text and '### 核心发现' in text:
            curated += 1
    ctx.stats['curated_new'] = curated
    ctx.stats['curated_ratio'] = '%d/%d' % (curated, len(ctx.today_pages))
    ctx.log.info('  今日深度提炼 %d/%d 篇' % (curated, len(ctx.today_pages)))
    if ctx.today_pages and curated == 0:
        # 线上实测: 45 次运行中 30 次提炼 0 篇，但提交信息仍写 "curated X/Y"，
        # 读者无法区分"没有全文可提炼"与"提炼流程坏了"。必须显式降级记账。
        ctx.degrade('深度提炼 0/%d 篇（无全文或提炼失败）' % len(ctx.today_pages))
    elif ctx.today_pages and curated < len(ctx.today_pages):
        ctx.degrade('深度提炼仅覆盖 %d/%d 篇' % (curated, len(ctx.today_pages)))


def phase6_evidence(ctx):
    """证据对象与实体增量更新。

    2026-11-02 线上事故：全量重写在 9p 挂载（G:）上偶发超过 900s 被杀，
    导致当天 phase6 之后的全部阶段（关系、假设、校验、commit）都没有执行。
    证据层是派生数据、且脚本幂等，因此改为：
      1) 默认只处理最近 2 天改动过的概念页（--changed-only），实体页仍按全库索引聚合；
      2) 超时/失败重试一次；
      3) 仍失败则降级并继续，而不是让整条管线停摆。
    """
    cmd = [PYTHON, '-u', ctx.script('batch_evidence_objects.py'),
           '--changed-only', '--since-days', '2', '--report-orphans']
    last = None
    for attempt in (1, 2):
        try:
            run_cmd(ctx, 'phase6_evidence', cmd, timeout=1800, check=True)
            return
        except StageFailure as exc:
            last = exc
            ctx.log.warn('  phase6_evidence 第 %d 次尝试失败: %s' % (attempt, exc))
    ctx.degrade('证据对象更新失败（已重试 1 次）：%s；关系/假设层沿用上一版证据' % last)


def phase6b_relationships(ctx):
    run_cmd(ctx, 'phase6b_relationships',
            [PYTHON, '-u', ctx.script('batch_relationships_v2.py')],
            timeout=600, check=False)


def phase7_synthesis(ctx):
    run_cmd(ctx, 'phase7_synthesis',
            [PYTHON, '-u', ctx.script('batch_synthesis.py'), '--update'],
            timeout=1200, check=False)


def phase8_hypotheses(ctx):
    run_cmd(ctx, 'phase8_hypotheses',
            [PYTHON, '-u', ctx.script('batch_hypotheses.py'), '--update'],
            timeout=900, check=False)


def phase8_5_pollution(ctx):
    try:
        from theme_filter import is_relevant_plant_paper
    except Exception as exc:
        raise SkipStage('theme_filter 不可用: %s' % exc)
    try:
        from purity_gate import classify_page as _classify_page
    except Exception:
        _classify_page = None
    flagged = []
    suspect = []
    for path in ctx.today_pages:
        try:
            content = open(path, encoding='utf-8', errors='ignore').read(3000)
        except Exception:
            continue
        tm = re.search(r'^#\s+(.+)$', content, re.M)
        title = tm.group(1).strip() if tm else ''
        am = re.search(r'## 摘要\s*\n+(.*?)(?=\n##|\Z)', content, re.DOTALL)
        abstract = re.sub(r'\s+', ' ', am.group(1)) if am else ''
        jm = re.search(r'期刊\*\*:?\s*(.+)', content)
        journal = re.sub(r'\*\*DOI\*\*.*', '', jm.group(1)).split('(')[0].strip() if jm else ''
        if not title and not abstract:
            continue
        ok, why = is_relevant_plant_paper(title, abstract, journal)
        if _classify_page is not None:
            verdict, preasons = _classify_page(path)
            if verdict == 'nonplant':
                flagged.append((os.path.basename(path),
                                'nonplant:' + ','.join(preasons[:2]), title[:50]))
                continue
            if verdict == 'suspect':
                suspect.append((os.path.basename(path), ','.join(preasons[:2]), title[:50]))
                continue
        if not ok:
            flagged.append((os.path.basename(path), why, title[:50]))
    ctx.stats['pollution_flagged'] = len(flagged)
    ctx.stats['purity_suspect'] = len(suspect)
    if suspect:
        ctx.log.warn('  纯度待审：%d 篇信号冲突（已导入，需人工确认）' % len(suspect))
        for name, why, title in suspect:
            ctx.log.warn('    [%s] %s' % (why[:26], title))
    if flagged:
        ctx.log.warn('  污染自检：%d 篇被标非植物，需人工复核' % len(flagged))
        for name, why, title in flagged:
            ctx.log.warn('    [%s] %s' % (why[:26], title))
    else:
        ctx.log.info('  污染自检通过：0 篇被标非植物')


def phase8_6_registry(ctx):
    run_cmd(ctx, 'phase8_6_registry',
            [PDF_PYTHON, '-u', ctx.script('pdf_concept_registry.py'),
             '--concepts', CONCEPTS_DIR, '--pdfs', PDF_DIR,
             '--out-dir', os.path.join(RAW_DIR, 'papers', 'maps')],
            timeout=900, check=False)


def phase8_7_validate(ctx):
    """知识库体检：只读，发现问题只记录不阻断当日更新。

    两个互补的检查：
      1. validate_kb.py      —— 全库结构（断链/字段/占位符/覆盖率）
      2. batch_synthesis.py --check —— synthesis 页面的数字自洽性
         （frontmatter 与正文计数必须同源；不得残留占位符或拼接残骸）
    """
    script = ctx.script('validate_kb.py')
    if not os.path.exists(script):
        raise SkipStage('validate_kb.py 不存在')
    rc = run_cmd(ctx, 'phase8_7_validate', [PYTHON, '-u', script], timeout=900, check=False)
    if rc != 0:
        ctx.log.warn('体检未通过（见上方输出），已记录但不阻断流水线')

    synth = ctx.script('batch_synthesis.py')
    if os.path.exists(synth):
        rc2 = run_cmd(ctx, 'phase8_7_validate', [PYTHON, '-u', synth, '--check'],
                      timeout=900, check=False)
        if rc2 != 0:
            ctx.log.warn('synthesis 页面存在数字不一致/占位符残留（见上方输出），已记录但不阻断')
    return rc


def phase9_translate(ctx):
    script = ctx.script('batch_translate_metabolism.py')
    if not os.path.exists(script):
        raise SkipStage('batch_translate_metabolism.py 不存在')
    run_cmd(ctx, 'phase9_translate', [PYTHON, '-u', script, '--today'],
            timeout=1200, check=False)


def git_commit(ctx):
    if not os.path.isdir(os.path.join(BASE, '.git')):
        raise SkipStage('非 git 仓库')
    paths = ['concepts', 'evidence', 'entities', 'relationships', 'synthesis',
             'hypotheses', 'research-programs', 'raw/papers/maps']
    existing = [p for p in paths if os.path.exists(os.path.join(BASE, p))]
    if not existing:
        raise SkipStage('无可提交目录')
    run_cmd(ctx, 'git_commit', ['git', 'add', '--'] + existing, timeout=120)
    status = subprocess.run(['git', 'diff', '--cached', '--name-only'],
                            cwd=BASE, capture_output=True, text=True)
    if not (status.stdout or '').strip():
        raise SkipStage('无待提交变更')
    msg = 'daily: %s — %s new papers, curated %s' % (
        ctx.today, ctx.stats.get('new_pages', 0), ctx.stats.get('curated_ratio', '0/0'))
    # 提交信息必须反映真实质量：0/N 提炼不能写得像正常完成。
    if ctx.stats.get('degraded'):
        msg += ' [degraded: %d]' % len(ctx.stats['degraded'])
    run_cmd(ctx, 'git_commit', ['git', 'commit', '-m', msg, '--no-verify'], timeout=300)
    ctx.stats['git_committed'] = True


def git_push(ctx):
    if not ctx.stats.get('git_committed'):
        raise SkipStage('本次未产生提交')
    run_cmd(ctx, 'git_push', ['git', 'push'], timeout=600, check=False)


class SkipStage(Exception):
    """阶段被有意跳过（非失败）。"""


def page_created(path):
    try:
        head = open(path, encoding='utf-8', errors='ignore').read(1200)
    except Exception:
        return ''
    m = re.search(r'^created:\s*(\d{4}-\d{2}-\d{2})', head, re.M)
    return m.group(1) if m else ''


def pages_created_on(day):
    """返回 frontmatter created 日期等于 day 的概念页（回放/补跑共用）。"""
    return sorted(p for p in snapshot_pages() if page_created(p) == day)


def _today_dois(ctx):
    dois = []
    for path in ctx.today_pages:
        doi = page_doi(path)
        if doi and doi not in dois:
            dois.append(doi)
    return dois


def build_stages(args):
    return [
        Stage('phase3_pubmed', 'PubMed 主题×物种检索与导入', phase3_pubmed,
              1800, True, ('daily_update.py',)),
        Stage('phase3b_multisource', 'OpenAlex/Crossref 补充检索与导入', phase3b_multisource,
              900, False, ('multi_source_search.py',)),
        Stage('phase3c_journal', '白名单期刊×主题双限定检索', phase3c_journal,
              2400, False, ('journal_focus_search.py',)),
        Stage('phase4_fulltext', 'Europe PMC 开放获取全文下载', phase4_fulltext,
              2400, False, ('download_epmc.py',), when=lambda c: c.has_new),
        Stage('phase4b_fallback', '非 OA 兜底通道（可选）', phase4b_fallback,
              2400, False, ('fill_missing_pdfs.py',), default_enabled=False,
              when=lambda c: c.has_new),
        Stage('phase4c_merge', 'daily_new 归并去重', phase4c_merge,
              600, True, (), when=lambda c: c.has_new),
        Stage('phase5_deep_curate', '当日新增文献深度提炼', phase5_deep_curate,
              3600, True, ('deep_curate_all.py',), when=lambda c: c.has_new),
        Stage('phase6_evidence', '证据对象与实体增量更新', phase6_evidence,
              1800, False, ('batch_evidence_objects.py',)),
        Stage('phase6b_relationships', '关系层增量生成', phase6b_relationships,
              600, False, ('batch_relationships_v2.py',)),
        Stage('phase7_synthesis', '综合页增量刷新', phase7_synthesis,
              1200, False, ('batch_synthesis.py',)),
        Stage('phase8_hypotheses', '假说与研究方案生成', phase8_hypotheses,
              900, False, ('batch_hypotheses.py',)),
        Stage('phase8_5_pollution', '当日新增页污染自检', phase8_5_pollution,
              300, True, ()),
        Stage('phase8_6_registry', 'PDF↔概念页溯源登记表', phase8_6_registry,
              900, False, ('pdf_concept_registry.py',)),
        Stage('phase8_7_validate', '知识库结构体检 + 综合页自洽（只读）', phase8_7_validate,
              900, False, ('validate_kb.py',)),
        Stage('phase9_translate', '标题翻译与交叉引用（可选）', phase9_translate,
              1200, False, ('batch_translate_metabolism.py',)),
        Stage('git_commit', '提交知识层变更', git_commit, 300, False, ()),
        Stage('git_push', '推送远端', git_push, 600, False, ()),
    ]


# ────────────────────────────── 预检 ──────────────────────────────
def preflight(ctx, stages, args):
    problems = []
    warnings = []
    for key in ('concepts', 'evidence', 'entities', 'relationships', 'synthesis',
                'hypotheses', 'research-programs'):
        if not os.path.isdir(os.path.join(BASE, key)):
            warnings.append('目录缺失，将自动创建: %s' % key)
    only = {x.strip() for x in (args.only or '').split(',') if x.strip()}
    skip = {x.strip() for x in (args.skip or '').split(',') if x.strip()}
    for stage in stages:
        if not _selected(stage, args, only, skip):
            continue
        for dep in stage.needs:
            if not os.path.exists(os.path.join(SCRIPTS, dep)):
                msg = '%s: 缺少依赖脚本 scripts/%s' % (stage.key, dep)
                (problems if stage.required else warnings).append(msg)
    if os.path.exists('/usr/bin/python3'):
        probe = subprocess.run([PDF_PYTHON, '-c', 'import fitz'],
                               capture_output=True, text=True)
        if probe.returncode != 0:
            problems.append('深度提炼依赖 PyMuPDF(fitz)，但 %s 无法 import' % PDF_PYTHON)
    else:
        warnings.append('未找到 /usr/bin/python3，PDF 阶段将使用 %s' % PYTHON)
    try:
        import theme_filter  # noqa: F401
        import species_registry  # noqa: F401
    except Exception as exc:
        problems.append('防污染模块导入失败: %s' % exc)
    for item in warnings:
        ctx.log.warn('预检: ' + item)
    if problems:
        for item in problems:
            ctx.log.error('预检失败: ' + item)
        return False
    ctx.log.info('预检通过（BASE=%s, pdf_python=%s）' % (BASE, PDF_PYTHON))
    return True


def ensure_dirs():
    for path in (CONCEPTS_DIR, EVIDENCE_DIR, ENTITIES_DIR, RELATIONSHIPS_DIR,
                 SYNTHESIS_DIR, HYPOTHESES_DIR, PROGRAMS_DIR, PDF_DIR):
        os.makedirs(path, exist_ok=True)


# ────────────────────────────── 主流程 ──────────────────────────────
def parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description='PlantSciKB 每日文献流水线（单一入口）',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='示例:\n'
               '  python3 scripts/daily_full_pipeline.py --dry-run\n'
               '  python3 scripts/daily_full_pipeline.py --only phase3_pubmed,phase5_deep_curate\n'
               '  python3 scripts/daily_full_pipeline.py --resume\n')
    ap.add_argument('--dry-run', action='store_true', help='只打印阶段计划，不执行')
    ap.add_argument('--list-stages', action='store_true', help='列出全部阶段后退出')
    ap.add_argument('--only', help='仅运行指定阶段（逗号分隔）')
    ap.add_argument('--skip', help='跳过指定阶段（逗号分隔）')
    ap.add_argument('--from', dest='from_stage', help='从指定阶段开始')
    ap.add_argument('--resume', action='store_true', help='跳过当日已成功的阶段')
    ap.add_argument('--keep-going', action='store_true', help='必需阶段失败后继续执行后续阶段')
    ap.add_argument('--lookback-days', type=int, default=1,
                    help='检索回溯天数（默认 1 天；补漏请显式给大值或用 --backfill）')
    ap.add_argument('--backfill', action='store_true',
                    help='回溯补漏模式：lookback 取 --backfill-days（默认 1095 天）')
    ap.add_argument('--backfill-days', type=int, default=1095,
                    help='--backfill 使用的回溯天数（默认 1095）')
    ap.add_argument('--phase3-timeout', type=int, default=3600,
                    help='PubMed 检索导入阶段超时秒数（默认 3600）')
    ap.add_argument('--max-papers', type=int, default=50, help='每通道最大导入数（默认 50）')
    ap.add_argument('--python', default=PYTHON, help='通用 Python 解释器')
    ap.add_argument('--pdf-python', default=PDF_PYTHON, help='带 PyMuPDF 的解释器')
    ap.add_argument('--no-git', action='store_true', help='不提交、不推送')
    ap.add_argument('--no-push', action='store_true', help='提交但不推送')
    ap.add_argument('--allow-scihub', action='store_true',
                    help='允许非 OA 兜底通道使用 Sci-Hub（默认关闭）')
    ap.add_argument('--force-phase3c', action='store_true', help='忽略 .phase3c_disable')
    ap.add_argument('--skip-preflight', action='store_true', help='跳过预检')
    ap.add_argument('--check', action='store_true', help='仅执行预检后退出')
    ap.add_argument('--date', help='按概念页 created 日期回放某一天（配合 --from/--only 使用）')
    ap.add_argument('--keep-temp', action='store_true', help='保留临时 DOI 文件')
    ap.add_argument('--quiet', action='store_true', help='减少控制台输出')
    ap.add_argument('--strict', action='store_true',
                    help='存在 degraded（跑完但质量不达标）时以非 0 退出，供 cron 报警')
    return ap.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.backfill:
        args.lookback_days = args.backfill_days
    global PYTHON, PDF_PYTHON
    PYTHON = args.python
    PDF_PYTHON = args.pdf_python
    stages = build_stages(args)

    if args.list_stages:
        for s in stages:
            print('%-22s required=%-5s default=%-5s %s'
                  % (s.key, s.required, s.default_enabled, s.title))
        return 0

    only = set(x.strip() for x in (args.only or '').split(',') if x.strip())
    skip = set(x.strip() for x in (args.skip or '').split(',') if x.strip())
    unknown = (only | skip) - {s.key for s in stages}
    if unknown:
        print('未知阶段: %s' % ', '.join(sorted(unknown)), file=sys.stderr)
        return 2

    ensure_runtime_dirs()
    today = args.date or datetime.now().strftime('%Y-%m-%d')
    if args.date:
        try:
            datetime.strptime(args.date, '%Y-%m-%d')
        except ValueError:
            print('--date 需为 YYYY-MM-DD', file=sys.stderr)
            return 2
    run_id = datetime.now().strftime('%Y-%m-%d_%H%M%S')
    run_dir = os.path.join(LOG_DIR, run_id)
    os.makedirs(run_dir, exist_ok=True)
    log = RunLogger(run_dir)
    state_path = os.path.join(STATE_DIR, today + '.json')
    state = {}
    if args.resume and os.path.exists(state_path):
        try:
            state = json.load(open(state_path, encoding='utf-8'))
        except Exception:
            state = {}
    ctx = Context(args=args, log=log, run_id=run_id, today=today, state=state)
    ctx.stats['base'] = BASE

    lock_fh = open(os.path.join(STATE_DIR, '.run.lock'), 'w')
    try:
        fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        log.error('已有流水线实例在运行（锁: %s）' % os.path.join(STATE_DIR, '.run.lock'))
        return 3

    log.info('=' * 62)
    log.info('PlantSciKB 流水线 %s  run=%s' % (today, run_id))
    log.info('BASE=%s' % BASE)
    log.info('SCRIPTS=%s' % SCRIPTS)

    if args.dry_run:
        log.info('DRY-RUN：仅展示计划')
        # 2026-11-02 修正：原先 dry-run 不认 --from，会把 --from 之前的阶段也印成 RUN，
        # 让人误以为会重跑检索导入。计划输出必须和真实执行一致，否则"预览"是假的。
        _keys = [s.key for s in stages]
        if args.from_stage and args.from_stage not in _keys:
            log.error('--from 指定的阶段不存在: %s' % args.from_stage)
            log.close()
            return 2
        _start = _keys.index(args.from_stage) if args.from_stage else 0
        for _i, s in enumerate(stages):
            enabled = _selected(s, args, only, skip) and _i >= _start
            deps = ','.join(s.needs) or '-'
            exists = all(os.path.exists(os.path.join(SCRIPTS, d)) for d in s.needs)
            if _i < _start:
                label = 'BEFORE'
            else:
                label = 'RUN' if enabled else 'SKIP'
            log.info('  %-22s %-8s deps=%-28s %s'
                     % (s.key, label, deps, '' if exists else '(缺少依赖)'))
        log.close()
        try:
            lock_fh.close()          # 2026-11-02：dry-run 提前返回时原来不释放 fd
        except Exception:
            pass
        return 0

    ensure_dirs()
    if not args.skip_preflight:
        if not preflight(ctx, stages, args):
            log.error('预检未通过，终止')
            log.close()
            return 2

    if args.check:
        log.info('预检完成（--check），未执行任何阶段')
        log.close()
        return 0

    if args.date:
        ctx.today_pages = pages_created_on(args.date)
        ctx.has_new = bool(ctx.today_pages)
        ctx.pre_pages = set()
        ctx.stats['new_pages'] = len(ctx.today_pages)   # 回放模式：摘要需反映命中数
        log.info('回放 %s：命中 %d 个概念页' % (args.date, len(ctx.today_pages)))
    elif args.from_stage:
        # 2026-11-02 修正：has_new 只在 phase3 执行后赋值，而 phase4/phase5 的
        # when=lambda c: c.has_new 依赖它。于是 `--from phase4_fulltext` 必然打印
        # "今日无新增文献"并跳过全文与提炼——补跑通道形同虚设（当天 149 篇因此
        # 一直没有全文/提炼）。补跑时按概念页 created 日期重建当天集合。
        ctx.today_pages = pages_created_on(today)
        ctx.has_new = bool(ctx.today_pages)
        ctx.stats['new_pages'] = len(ctx.today_pages)
        log.info('补跑 %s：命中 %d 个当日概念页' % (today, len(ctx.today_pages)))

    state.setdefault('date', today)
    state.setdefault('stages', {})
    start_idx = 0
    if args.from_stage:
        keys = [s.key for s in stages]
        if args.from_stage not in keys:
            log.error('--from 指定的阶段不存在: %s' % args.from_stage)
            return 2
        start_idx = keys.index(args.from_stage)

    ctx.pre_pages = snapshot_pages()
    failures = []
    for stage in stages[start_idx:]:
        if not _selected(stage, args, only, skip):
            log.info('[SKIP] %s — 未选中' % stage.key)
            continue
        if stage.when is not None:
            # has_new 在 phase3 之后才能确定
            if stage.key.startswith(('phase4', 'phase5')) and not ctx.has_new:
                log.info('[SKIP] %s — 今日无新增文献' % stage.key)
                state['stages'][stage.key] = {'status': 'skipped'}
                continue
        prev = state['stages'].get(stage.key, {})
        if args.resume and prev.get('status') == 'ok':
            log.info('[SKIP] %s — --resume 已完成' % stage.key)
            continue
        if stage.key == 'phase3_pubmed':
            ctx.pre_pages = snapshot_pages()

        log.info('▶ %s — %s' % (stage.key, stage.title))
        state['stages'][stage.key] = {'status': 'running', 'started': datetime.now().isoformat(timespec='seconds')}
        started = time.time()
        try:
            stage.func(ctx)
            status = 'ok'
        except SkipStage as exc:
            status = 'skipped'
            log.info('[SKIP] %s — %s' % (stage.key, exc))
        except StageFailure as exc:
            status = 'failed'
            msg = '%s 失败: %s' % (stage.key, exc)
            (log.error if stage.required else log.warn)(msg)
            failures.append((stage.key, stage.required, str(exc)))
        except Exception as exc:
            status = 'failed'
            log.error('%s 异常: %s' % (stage.key, exc))
            log.error(traceback.format_exc(limit=4))
            failures.append((stage.key, stage.required, str(exc)))

        elapsed = round(time.time() - started, 1)
        state['stages'][stage.key] = {'status': status, 'seconds': elapsed,
                                      'finished': datetime.now().isoformat(timespec='seconds')}
        _save_state(state_path, state)

        if stage.key == 'phase3_pubmed':
            ctx.today_pages = sorted(snapshot_pages() - ctx.pre_pages)
            ctx.has_new = bool(ctx.today_pages)
            ctx.stats['new_pages'] = len(ctx.today_pages)
            log.info('  今日新增概念页: %d' % len(ctx.today_pages))

        hard = [f for f in failures if f[1]]
        if hard and not args.keep_going:
            log.error('必需阶段失败，终止后续阶段（--keep-going 可继续）')
            break

    # 收尾
    if not ctx.today_pages:
        ctx.today_pages = sorted(snapshot_pages() - ctx.pre_pages)
        ctx.stats['new_pages'] = len(ctx.today_pages)
    ctx.stats['stages'] = {k: v.get('status') for k, v in state.get('stages', {}).items()}
    ctx.stats['failures'] = [{'stage': k, 'required': r, 'error': e} for k, r, e in failures]
    ctx.stats['finished'] = datetime.now().isoformat(timespec='seconds')
    _save_state(state_path, state)
    with open(os.path.join(run_dir, 'summary.json'), 'w', encoding='utf-8') as fh:
        json.dump(ctx.stats, fh, ensure_ascii=False, indent=2)

    if not args.keep_temp:
        for path in ctx.temp_files:
            try:
                os.remove(path)
            except OSError:
                pass

    hard = [f for f in failures if f[1]]
    soft = [f for f in failures if not f[1]]
    log.info('=' * 62)
    log.info('完成：新增 %d 篇，提炼 %s，失败 %d（必需 %d）'
             % (ctx.stats.get('new_pages', 0), ctx.stats.get('curated_ratio', '—'),
                len(failures), len(hard)))
    degraded = ctx.stats.get('degraded') or []
    if degraded:
        log.warn('降级记录 %d 条：' % len(degraded))
        for d in degraded:
            log.warn('  - %s' % d)
    log.info('日志目录: %s' % run_dir)
    log.close()
    if hard:
        return 1
    if args.strict and degraded:
        return 1
    return 0


def _selected(stage, args, only, skip):
    """判定阶段是否执行；--skip 与 --no-git 等开关优先于 --only。"""
    if stage.key in skip:
        return False
    if stage.key in ('git_commit', 'git_push') and args.no_git:
        return False
    if stage.key == 'git_push' and args.no_push:
        return False
    if stage.key == 'phase4b_fallback' and not args.allow_scihub:
        return False
    if only:
        return stage.key in only
    if not stage.default_enabled and not args.allow_scihub:
        return False
    return True


def _save_state(path, state):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as fh:
        json.dump(state, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


if __name__ == '__main__':
    sys.exit(main())