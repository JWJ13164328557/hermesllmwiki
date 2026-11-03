#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pipeline_selfcheck.py — 每日流水线运行后的闭环自检。

为什么需要它
------------
过去"修好了"只体现在单元测试和手工回放里，日报上看不到。第二天 cron 一跑，
用户仍然无法判断闸门是否真的生效。本脚本把可复核的断言写进当天日报：

  1. 闸门离线回放：7 个历史坏例必须拒收，5 个正当植物论文必须放行；
  2. 当日新增页逐页复查：研究对象非植物或不属于八主题的，必须为 0；
  3. 文献类型分层：更正/撤稿/社论等页面保留，但证据池泄漏必须为 0；
  4. synthesis 与 hypotheses 的证据数逐主题相等，正文已重建；
  5. 标题异常（空标题 / 标题就是 DOI）必须为 0；
  6. 日报“实际新增页面”与磁盘 created 计数不得倒挂；
  7. evidence_type 空值必须为 0。

只读知识内容，唯一写入是日报的自检段与 _review/selfcheck 审计文件。
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb_paths import (BASE, CONCEPTS_DIR, EVIDENCE_DIR, SYNTHESIS_DIR,
                      HYPOTHESES_DIR, RELATIONSHIPS_DIR)

TODAY = datetime.now().strftime('%Y-%m-%d')
START = '<!-- PIPELINE-SELFCHECK:START -->'
END = '<!-- PIPELINE-SELFCHECK:END -->'

BAD_CASES = [
    ('Carbon quantum dots from apple juice for detection of Fe3+', 'apple juice carbon dots sensor'),
    ('Tea polyphenols inhibit Staphylococcus aureus biofilm formation', 'Staphylococcus aureus biofilm'),
    ('Microbial quality and Salmonella contamination of fresh-cut produce', 'Salmonella fresh food'),
    ('Bacteriophage therapy against Yersinia enterocolitica', 'Yersinia enterocolitica phage'),
    ('Effects of dietary supplementation on broiler chicken production performance', 'broiler chicken growth performance'),
    ('4D printing in tissue regeneration', '4D printing tissue regeneration'),
    ('Ginsenoside Rg3 alleviates colitis in mice', 'mouse colitis ginsenoside'),
]
GOOD_CASES = [
    ('Single-cell transcriptomics of rice root', 'Oryza sativa root scRNA-seq'),
    ('Drought stress response in Arabidopsis thaliana', 'Arabidopsis drought tolerance'),
    ('CRISPR knockout of SlGRAS9 in tomato fruit', 'Solanum lycopersicum fruit ripening'),
    ('Phytophthora resistance in potato', 'Solanum tuberosum late blight resistance'),
    ('Maize leaf development transcriptome', 'Zea mays leaf development'),
]


def _read(path):
    return io.open(path, encoding='utf-8', errors='replace').read()


def _fm(text):
    if not text.startswith('---'):
        return ''
    end = text.find('\n---', 3)
    return text[3:end] if end > 0 else ''


def _field(fm, key):
    m = re.search(r'^%s\s*:\s*"?([^"\n]*)"?\s*$' % re.escape(key), fm, re.M)
    return m.group(1).strip() if m else ''


def _title_body(text):
    fm, body = _fm(text), text
    t = _field(fm, 'title')
    if not t:
        m = re.search(r'^#\s+(.+)$', body, re.M)
        t = m.group(1).strip() if m else ''
    return t, fm, body


def gate_replay():
    import organism_scope as OS
    from topic_gate import is_core_topic
    bad_ok = 0
    bad_detail = []
    for title, abstract in BAD_CASES:
        org = OS.import_decision(title, abstract, 'Food Chemistry')[0]
        topic_ok, why = is_core_topic(title, abstract, 'Food Chemistry')
        rejected = (org == 'drop') or (not topic_ok)
        bad_ok += int(rejected)
        if not rejected:
            bad_detail.append(title + ' -> organism=%s topic=%s' % (org, why or 'pass'))
    good_ok = 0
    good_detail = []
    for title, abstract in GOOD_CASES:
        org = OS.import_decision(title, abstract, 'Plant Cell')[0]
        topic_ok, why = is_core_topic(title, abstract, 'Plant Cell')
        passed = (org != 'drop') and topic_ok
        good_ok += int(passed)
        if not passed:
            good_detail.append(title + ' -> organism=%s topic=%s' % (org, why))
    ok = bad_ok == len(BAD_CASES) and good_ok == len(GOOD_CASES)
    detail = '坏例拒收 %d/%d，正例放行 %d/%d' % (
        bad_ok, len(BAD_CASES), good_ok, len(GOOD_CASES))
    if bad_detail or good_detail:
        detail += '；' + '；'.join((bad_detail + good_detail)[:4])
    return ok, detail


def today_pages_scope():
    import organism_scope as OS
    from topic_gate import is_core_topic
    bad = []
    n = 0
    for fn in sorted(os.listdir(CONCEPTS_DIR)):
        if not fn.endswith('.md'):
            continue
        p = os.path.join(CONCEPTS_DIR, fn)
        text = _read(p)
        fm = _fm(text)
        if _field(fm, 'created') != TODAY:
            continue
        n += 1
        f = OS.page_fields(text)
        org = OS.import_decision(f['title'], f['abstract'], f['journal'],
                                 f['species'], f['themes'], f['tags'])[0]
        topic_ok, why = is_core_topic(f['title'], f['abstract'], f['journal'])
        if org == 'drop' or not topic_ok:
            bad.append('%s -> organism=%s topic=%s' % (fn, org, why or 'pass'))
    return (not bad), '当日新增 %d 页，越界 %d 页%s' % (
        n, len(bad), ('；' + '；'.join(bad[:4])) if bad else '')


def article_kind_layer():
    import article_kind as AK
    import organism_scope as OS
    counts = {}
    non_evidence = 0
    for fn in os.listdir(CONCEPTS_DIR):
        if not fn.endswith('.md'):
            continue
        text = _read(os.path.join(CONCEPTS_DIR, fn))
        kind = AK.kind_of(_fm(text))
        counts[kind] = counts.get(kind, 0) + 1
        if not AK.is_evidence_eligible(kind):
            non_evidence += 1
    table = OS.paper_scope_table(CONCEPTS_DIR)
    leaks = []
    for fn in sorted(os.listdir(EVIDENCE_DIR)):
        if not fn.endswith('.md'):
            continue
        text = _read(os.path.join(EVIDENCE_DIR, fn))
        doi = _field(_fm(text), 'doi').lower().rstrip('.')
        rec = table.get(doi) or {}
        if (rec.get('article_kind') or 'research') not in ('research', 'review'):
            leaks.append(fn)
    ok = not leaks
    detail = '非研究页 %d 页（保留不删）；证据池泄漏 %d 条' % (non_evidence, len(leaks))
    if leaks:
        detail += '；' + '、'.join(leaks[:5])
    return ok, detail


def synthesis_hypothesis_consistency():
    syn = {}
    for fn in os.listdir(SYNTHESIS_DIR):
        if not fn.endswith('.md'):
            continue
        fm = _fm(_read(os.path.join(SYNTHESIS_DIR, fn)))
        syn[fn[:-3]] = (_field(fm, 'total_evidence'), _field(fm, 'body_status'))
    hyp = {}
    for fn in os.listdir(HYPOTHESES_DIR):
        if not fn.endswith('.md'):
            continue
        fm = _fm(_read(os.path.join(HYPOTHESES_DIR, fn)))
        hyp[fn[:-3]] = _field(fm, 'total_evidence')
    diffs, not_rebuilt = [], []
    for k, (ev, status) in sorted(syn.items()):
        if k not in hyp:
            diffs.append('%s: 缺 hypotheses' % k)
        elif ev != hyp[k]:
            diffs.append('%s: syn=%s hyp=%s' % (k, ev, hyp[k]))
        if not status.startswith('rebuilt-'):
            not_rebuilt.append(k)
    ok = not diffs and not not_rebuilt
    detail = '主题数 %d；证据数不一致 %d；正文未重建 %d' % (
        len(syn), len(diffs), len(not_rebuilt))
    if diffs or not_rebuilt:
        detail += '；' + '；'.join((diffs + not_rebuilt)[:4])
    return ok, detail


def relationship_layer():
    """关系层语义体检。

    2026-11-03 第 12 轮：关系页只由"同一证据对象中同时出现"生成，属于共现，
    不是调控。此前页面标题写成 Regulatory Relationships，下游与读者都会把它
    当作因果证据。本检查保证：标题不含 regulat*；frontmatter 明确声明
    relationship_kind=co-occurrence 且 causal_claim=false；正文含使用限制。
    """
    bad = []
    n = 0
    if not os.path.isdir(RELATIONSHIPS_DIR):
        return True, '关系层目录不存在（跳过）'
    for fn in sorted(os.listdir(RELATIONSHIPS_DIR)):
        if not fn.endswith('.md'):
            continue
        n += 1
        text = _read(os.path.join(RELATIONSHIPS_DIR, fn))
        fm = _fm(text)
        title = (_field(fm, 'title') or '') + ' ' + (_title_body(text)[0] or '')
        problems = []
        if re.search(r'regulat', title, re.I):
            problems.append('标题含 regulat*')
        if (_field(fm, 'relationship_kind') or '').strip('"') != 'co-occurrence':
            problems.append('缺 relationship_kind=co-occurrence')
        if (_field(fm, 'causal_claim') or '').strip('"').lower() != 'false':
            problems.append('缺 causal_claim=false')
        if '不是调控' not in text:
            problems.append('正文缺语义边界说明')
        if problems:
            bad.append('%s(%s)' % (fn, '、'.join(problems)))
    ok = not bad
    detail = '关系页 %d 个；语义越权 %d 个' % (n, len(bad))
    if bad:
        detail += '；' + '；'.join(bad[:4])
    return ok, detail


def title_anomalies():
    """标题体检。</p>

    2026-11-03 第 9 轮修正：旧实现只看 frontmatter 的 title:，于是"自检 PASS、
    读者仍看到 DOI 当 H1"——13 篇页面的 H1 是 DOI/Abstract/截断串。Obsidian 展示
    的是 H1，所以必须两个都查。另加"标题串被参考文献粘连"的检测（Crossref 导入
    偶发把 reference list 写进 title，最长一条 26k 字符）。
    """
    DOI_ONLY = re.compile(r'^10\.\d{4,9}/\S+$', re.I)
    PLACEHOLDER = {'abstract', 'untitled', 'no title', 'unknown', '摘要'}
    bad, unresolved = [], 0
    for fn in os.listdir(CONCEPTS_DIR):
        if not fn.endswith('.md'):
            continue
        text = _read(os.path.join(CONCEPTS_DIR, fn))
        fm = _fm(text)
        fm_title = (_field(fm, 'title') or '').strip()
        h1 = (_title_body(text)[0] or '').strip()
        h1 = re.sub(r'^#+\s*', '', h1)
        if _field(fm, 'title_status') == 'unresolved':
            unresolved += 1
        if not h1:
            bad.append(fn + ': h1-empty')
        elif DOI_ONLY.match(h1):
            bad.append(fn + ': h1-doi')
        elif h1.lower() in PLACEHOLDER:
            bad.append(fn + ': h1-placeholder')
        # "参考文献粘连"判据：真标题可以很长（ESC 共识声明就 155 字符），
        # 但不会内嵌多个 DOI 链接或出版社的 "Available from:" 串。
        if fm_title.count('https://doi.org') >= 2 or 'Available from' in fm_title \
                or len(fm_title) > 1200:
            bad.append(fn + ': title-blob')
    return (not bad), '标题异常 %d 条；标题待补 %d 条%s' % (
        len(bad), unresolved,
        ('；' + '；'.join(bad[:4])) if bad else '')


def evidence_type_health():
    empty, total, nonarticle = 0, 0, 0
    for fn in os.listdir(EVIDENCE_DIR):
        if not fn.endswith('.md'):
            continue
        total += 1
        fm = _fm(_read(os.path.join(EVIDENCE_DIR, fn)))
        if not _field(fm, 'evidence_type'):
            empty += 1
        if RULE_VERSION not in fm:
            nonarticle += 1
    return (empty == 0), 'evidence %d 条；类型空值 %d 条；未按 %s 重标 %d 条' % (
        total, empty, RULE_VERSION, nonarticle)


def report_honesty():
    runs_dir = os.path.join(BASE, '_review', 'daily_runs')
    if not os.path.isdir(runs_dir):
        return True, '无 daily_runs 目录（本次未执行导入）'
    files = sorted(f for f in os.listdir(runs_dir)
                   if f.startswith(TODAY + '_') and f.endswith('.md'))
    imported = 0
    for fn in files:
        text = _read(os.path.join(runs_dir, fn))
        for m in re.finditer(r'^实际新增页面:\s*(\d+)\s*篇', text, re.M):
            imported += int(m.group(1))
        if re.search(r'^候选（通过过滤）:\s*(\d+)\s*篇', text, re.M) and '实际新增页面' not in text:
            return False, '%s 只有候选数、没有实际写入数' % fn
    created = 0
    for fn in os.listdir(CONCEPTS_DIR):
        if fn.endswith('.md') and _field(_fm(_read(os.path.join(CONCEPTS_DIR, fn))), 'created') == TODAY:
            created += 1
    ok = created >= imported
    detail = '日报累计实际新增 %d 篇；磁盘当日 created %d 篇；差额 %+d（正数=其他通道）' % (
        imported, created, created - imported)
    return ok, detail



CAUSAL_TYPES = ('genetic perturbation', 'protein interaction', 'DNA binding/regulation')
RULE_VERSION = 'rule-v4-20261103'
# 只把“同一主题的旧 ID”算作别名残留。single-cell / spatial / scrnaseq /
# epigenetics 这类是检索关键词，不是主题 ID，归到主题时由 THEME_TAG_ALIASES
# 处理即可，不应算残留（否则每轮都会因为关键词标签而假 FAIL）。
ALIAS_TAGS = frozenset({
    'single-cell-spatial', 'metabolism-np', 'epigenetics-gr',
})

_LEGACY_THEME_ID = re.compile(r'^(single-cell-spatial|metabolism-np|epigenetics-gr)$')


def _alias_hits(tags):
    """返回该页标签里的别名残留数（含 '#metabolism-np' 这类带井号的脏标签）。"""
    n = 0
    for t in tags:
        raw = (t or '').strip()
        if raw.startswith('#'):
            n += 1
            continue
        if _LEGACY_THEME_ID.match(raw.lower().replace('_', '-')):
            n += 1
    return n


def _tags(fm):
    raw = _field(fm, 'tags') or _field(fm, 'themes') or ''
    if raw.startswith('['):
        return [x.strip().strip('"\'') for x in raw.strip('[]').split(',') if x.strip()]
    return []


def _tags_both(fm):
    """论文页同时有 tags(检索关键词) 与 themes(主题归属)，两者都要看。"""
    out = []
    for key in ('tags', 'themes'):
        raw = _field(fm, key) or ''
        if raw.startswith('['):
            out.extend(x.strip().strip('"\'') for x in raw.strip('[]').split(',')
                       if x.strip())
    return out


def evidence_semantics():
    """证据语义体检：不仅看空值，还看判别力。

    只检查“字段非空”会放过 89% descriptive 的旧状态——字段填满但没有判别力。
    本检查同时报告因果级占比与规则置信度分布，阈值设在“描述性 <= 85%、
    因果级 >= 10%”，低于阈值直接 FAIL。
    """
    total = empty = descriptive = causal = lowconf = norole = nonfinding = 0
    for fn in os.listdir(EVIDENCE_DIR):
        if not fn.endswith('.md'):
            continue
        total += 1
        fm = _fm(_read(os.path.join(EVIDENCE_DIR, fn)))
        et = (_field(fm, 'evidence_type') or '').strip()
        if not et:
            empty += 1
        if et == 'descriptive/observational':
            descriptive += 1
        if et in CAUSAL_TYPES:
            causal += 1
        if (_field(fm, 'evidence_type_confidence') or '').strip() == 'low':
            lowconf += 1
        role = (_field(fm, 'claim_role') or '').strip()
        if not role:
            norole += 1
        elif role != 'finding':
            nonfinding += 1
    d_pct = 100.0 * descriptive / max(1, total)
    c_pct = 100.0 * causal / max(1, total)
    ok = empty == 0 and d_pct <= 85.0 and c_pct >= 10.0 and norole == 0
    return ok, ('evidence %d；空类型 %d；描述性 %.1f%%；因果级 %.1f%%；低置信 %d（%.0f%%）；'
                '论断角色缺字段 %d；非发现句 %d 条（已排除出证据池）'
                % (total, empty, d_pct, c_pct, lowconf, 100.0 * lowconf / max(1, total),
                   norole, nonfinding))


def theme_coverage():
    """八主题覆盖率与标签别名体检。

    2026-11-03 第 13 轮：旧口径只统计“有标签”的页面，把 papers/metabolism 这类
    泛化桶也算成覆盖，导致 22% 被说成“覆盖面广”。本检查要求：
      * 证据主题归属 >= 65%（theme_status=mapped 或规范主题标签）；
      * 论文主题归属 >= 60%；
      * 证据/论文标签中不得残留别名（metabolism-np、single-cell-spatial 等）。
    """
    import themes as th
    ev_total = ev_mapped = paper_total = paper_mapped = alias = 0
    for fn in os.listdir(EVIDENCE_DIR):
        if not fn.endswith('.md'):
            continue
        ev_total += 1
        fm = _fm(_read(os.path.join(EVIDENCE_DIR, fn)))
        tags = _tags_both(fm)
        alias += _alias_hits(tags)
        if (_field(fm, 'theme_status') or '') == 'mapped' or th.themes_from_tags(tags):
            ev_mapped += 1
    # 注意：CONCEPTS_DIR 本身已经是 <BASE>/concepts/papers（见 kb_paths.py）。
    # 旧实现又拼了一层 'papers'，目录不存在 → 论文归属恒为 0/0（假 FAIL）。
    pdir = CONCEPTS_DIR
    if os.path.isdir(pdir):
        for fn in os.listdir(pdir):
            if not fn.endswith('.md'):
                continue
            paper_total += 1
            fm = _fm(_read(os.path.join(pdir, fn)))
            tags = _tags_both(fm)
            alias += _alias_hits(tags)
            if (_field(fm, 'theme_status') or '') == 'mapped' or th.themes_from_tags(tags):
                paper_mapped += 1
    ev_pct = 100.0 * ev_mapped / max(1, ev_total)
    p_pct = 100.0 * paper_mapped / max(1, paper_total)
    ok = ev_pct >= 65.0 and p_pct >= 60.0 and alias == 0
    return ok, ('证据主题归属 %d/%d（%.1f%%）；论文归属 %d/%d（%.1f%%）；别名残留 %d'
                % (ev_mapped, ev_total, ev_pct, paper_mapped, paper_total, p_pct, alias))


def synthesis_quality():
    """综合页是否仍是“数据摘要”而非可读综述。

    只查计数器会得到“0/8 问题”的假绿。本检查要求每页：
      * body_status 为 rebuilt-*（正文已重建，不是历史正文）；
      * 含第 0 节“综述提要”；
      * 行内证据链接 >= 1 处/500 中文字符。
    """
    bad = []
    n = 0
    for fn in sorted(os.listdir(SYNTHESIS_DIR)):
        if not fn.endswith('.md'):
            continue
        n += 1
        t = _read(os.path.join(SYNTHESIS_DIR, fn))
        fm = _fm(t)
        status = (_field(fm, 'body_status') or '')
        zh = len(re.findall(r'[\u4e00-\u9fff]', t))
        links = len(re.findall(r'\[\[[^\]]+\]\]', t))
        density = 500.0 * links / max(1, zh)
        problems = []
        if not status.startswith('rebuilt-'):
            problems.append('未重建')
        if '## 0. 综述提要' not in t:
            problems.append('缺提要')
        if density < 1.0:
            problems.append('引用密度 %.1f<1' % density)
        if problems:
            bad.append('%s(%s)' % (fn[:-3], '、'.join(problems)))
    return (not bad), '综合页 %d；不合格 %d%s' % (
        n, len(bad), ('；' + '；'.join(bad[:4])) if bad else '')


def hypothesis_balance():
    """假说分布与模板化体检。"""
    import themes as th
    counts, bad = {}, []
    for theme_id in th.THEMES:
        path = os.path.join(HYPOTHESES_DIR, theme_id + '.md')
        if not os.path.exists(path):
            bad.append('%s(缺页)' % theme_id)
            continue
        fm = _fm(_read(path))
        try:
            n = int(_field(fm, 'total_hypotheses') or 0)
        except ValueError:
            n = 0
        counts[theme_id] = n
        generic = (_field(fm, 'specificity_generic') or '0').strip('"')
        if n < 3:
            bad.append('%s(仅%d条)' % (theme_id, n))
        if generic not in ('0', ''):
            bad.append('%s(通用方案%s条)' % (theme_id, generic))
    spread = '、'.join('%s=%d' % (th.THEME_META[k]['title_zh'], v)
                      for k, v in counts.items())
    return (not bad), '假说分布：%s%s' % (spread, ('；问题：' + '；'.join(bad[:4])) if bad else '')


BANNER_START = '<!-- SELFCHECK-FAIL-BANNER:START -->'
BANNER_END = '<!-- SELFCHECK-FAIL-BANNER:END -->'


def build_banner(rows, failed):
    """FAIL 时在日报**顶部**插入可见横幅；全 PASS 时返回空串（横幅被移除）。

    为什么需要：自检表在日报末尾，08:00 的 cron 报告被截断/被只看开头时，
    FAIL 会被埋掉。横幅把"今天有 N 项没通过"放到第一屏，且不改动正文统计。
    """
    if not failed:
        return ''
    bad = ['%s（%s）' % (n, d.replace('|', '/')) for n, ok, d in rows if not ok]
    return '\n'.join([
        BANNER_START,
        '> [!WARNING] 本次运行有 **%d 项自检未通过**，结果需在下一轮前处理：' % failed,
    ] + ['> - %s' % b for b in bad] + [
        '>',
        '> 详见文末「运行后闭环自检」表与 `_review/selfcheck/%s.json`。' % TODAY,
        BANNER_END,
    ])


def build_report(rows):
    lines = [START, '', '## 运行后闭环自检（自动生成，可复核）', '',
             '| 检查项 | 结果 | 说明 |', '|---|---|---|']
    for name, ok, detail in rows:
        lines.append('| %s | %s | %s |' % (name, 'PASS' if ok else 'FAIL', detail.replace('|', '/')))
    lines += ['', '> 本段由 `pipeline_selfcheck.py` 在流水线末尾生成；'
              'FAIL 不等于当天数据一定不可用，但必须在下一轮运行前处理。', '', END]
    return '\n'.join(lines)


def _strip_banner(text):
    """移除横幅并归一化空行，保证"先删后插"幂等（重复运行不叠加空行）。"""
    text = re.sub(re.escape(BANNER_START) + r'.*?' + re.escape(BANNER_END) + r'\n*',
                  '', text, flags=re.S)
    return re.sub(r'\n{3,}', '\n\n', text)


def _insert_banner(text, banner):
    """插在一级标题（及其后的日期行）之后，保证出现在第一屏。"""
    lines = text.split('\n')
    pos = 0
    for i, ln in enumerate(lines[:8]):
        if ln.startswith('# '):
            pos = i + 1
            break
    while pos < len(lines) and (not lines[pos].strip()
                                or re.match(r'^\d{4}-\d{2}-\d{2}$', lines[pos].strip())):
        pos += 1
    head = '\n'.join(lines[:pos]).rstrip('\n')
    tail = '\n'.join(lines[pos:])
    return head + '\n\n' + banner + '\n\n' + tail.lstrip('\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--strict', action='store_true', help='有 FAIL 时返回非零退出码')
    ap.add_argument('--no-append', action='store_true', help='只打印，不写日报')
    a = ap.parse_args()

    checks = [
        ('闸门离线回放', gate_replay),
        ('当日新增页领域复查', today_pages_scope),
        ('文献类型分层', article_kind_layer),
        ('综合页/假说页证据一致', synthesis_hypothesis_consistency),
        ('标题异常', title_anomalies),
        ('关系层语义', relationship_layer),
        ('证据类型完整性', evidence_type_health),
        ('证据语义判别力', evidence_semantics),
        ('主题覆盖与标签别名', theme_coverage),
        ('综合页综述质量', synthesis_quality),
        ('假说分布与模板化', hypothesis_balance),
        ('日报计数诚实性', report_honesty),
    ]
    rows, failed = [], 0
    for name, fn in checks:
        try:
            ok, detail = fn()
        except Exception as exc:
            ok, detail = False, '检查异常: %s: %s' % (type(exc).__name__, exc)
        rows.append((name, ok, detail))
        failed += int(not ok)
        print(('PASS' if ok else 'FAIL'), name, '|', detail)

    block = build_report(rows)
    out_dir = os.path.join(BASE, '_review', 'selfcheck')
    os.makedirs(out_dir, exist_ok=True)
    io.open(os.path.join(out_dir, TODAY + '.md'), 'w', encoding='utf-8', newline='\n').write(block + '\n')
    io.open(os.path.join(out_dir, TODAY + '.json'), 'w', encoding='utf-8', newline='\n').write(
        json.dumps({'date': TODAY, 'failed': failed,
                    'checks': [{'name': n, 'ok': ok, 'detail': d} for n, ok, d in rows]},
                   ensure_ascii=False, indent=1))
    if not a.no_append:
        report = os.path.join(BASE, 'daily_report.md')
        if os.path.exists(report):
            text = _read(report)
            if START in text and END in text:
                text = re.sub(re.escape(START) + r'.*?' + re.escape(END), block, text, flags=re.S)
            else:
                text = text.rstrip() + '\n\n' + block + '\n'
            text = _strip_banner(text)
            banner = build_banner(rows, failed)
            if banner:
                text = _insert_banner(text, banner)
            io.open(report, 'w', encoding='utf-8', newline='\n').write(text)
    print('SELFCHECK failed=%d -> %s' % (failed, os.path.join(out_dir, TODAY + '.json')))
    return 1 if (a.strict and failed) else 0


if __name__ == '__main__':
    sys.exit(main())
