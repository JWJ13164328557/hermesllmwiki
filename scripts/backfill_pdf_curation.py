# -*- coding: utf-8 -*-
"""PDF 全文回灌：把"磁盘上有全文、页面却没提炼"的文献补进知识库。

背景（2026-11-03 体检）
----------------------
* 磁盘 2469 份 PDF / raw 9.4G，但只有 1221 页标了 PDF 全文（17%）；
* 存在约 1000+ 份"已下载但从未被提炼"的本地全文 —— 这是最便宜的增量；
* 根因不是 PDF 缺失，而是提炼阶段的可达性：`deep_curate_all.py` 的
  DOIs 过滤按字符串精确匹配，Annual Reviews 这类"页面 DOI 带文章号、
  PDF 用短前缀"的文献全部漏掉。

做法
----
1. 复用 check_pdf_coverage.collect_pdf_records() 解析全部 PDF 的 DOI；
2. DOI 与概念页做「精确 + 前缀容错」匹配；
3. 判定页面是否已提炼（有 `**来源类型**` 且 `### 核心发现`）；
4. 输出清单 TSV；`--apply` 时写 DOI 清单并调用 deep_curate_all.py
   （同一套提炼代码，避免两套逻辑再次分叉）。

用法
----
    python3 scripts/backfill_pdf_curation.py --dry-run
    python3 scripts/backfill_pdf_curation.py --apply --out /tmp/backfill_dois.txt
"""
import argparse
import collections
import io
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb_paths import BASE
from check_pdf_coverage import collect_pdf_records

CONCEPTS_DIR = os.path.join(BASE, 'concepts', 'papers')
TOP_DIR = os.path.join(BASE, 'concepts')
SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deep_curate_all.py')


def build_index():
    """DOI -> 页面路径；同时建前缀索引用于容错。"""
    exact, prefix = {}, collections.defaultdict(list)
    dirs = [CONCEPTS_DIR, TOP_DIR]
    seen = set()
    for d in dirs:
        if not os.path.isdir(d):
            continue
        for fn in os.listdir(d):
            if not fn.endswith('.md'):
                continue
            p = os.path.join(d, fn)
            if p in seen:
                continue
            seen.add(p)
            try:
                head = io.open(p, encoding='utf-8', errors='ignore').read(3000)
            except OSError:
                continue
            m = re.search(r'doi:\s*"?\s*(10\.\d{4,}/[^\s\n"\]\]]+)', head, re.I)
            if not m:
                continue
            doi = m.group(1).rstrip('/.')
            exact.setdefault(doi.lower(), p)
            prefix[doi.lower()].append(p)
    return exact


def resolve(doi, exact):
    """精确 → 剥后缀（PDF 常用短前缀）→ 加后缀（PDF 比页面更长）三步。"""
    d = (doi or '').lower().rstrip('/.')
    if not d:
        return None
    if d in exact:
        return exact[d]
    parts = d.split('-')
    for i in range(1, min(3, len(parts))):
        cand = '-'.join(parts[:-i])
        if cand in exact:
            return exact[cand]
    for key in exact:
        if key.startswith(d + '-'):
            return exact[key]
    return None


def is_curated(path):
    try:
        t = io.open(path, encoding='utf-8', errors='ignore').read()
    except OSError:
        return False
    return ('**来源类型**' in t) and ('### 核心发现' in t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--out', default='')
    ap.add_argument('--limit', type=int, default=0)
    args = ap.parse_args()
    dry = not args.apply

    exact = build_index()
    records = collect_pdf_records()
    stats = collections.Counter()
    targets = []          # (doi, page, pdf)
    unresolved = []

    for rec in records:
        stats['pdf_seen'] += 1
        doi = rec.get('doi')
        if doi:
            doi = re.sub(r'\.pdf$', '', str(doi), flags=re.I).rstrip('.-')
        if not doi:
            stats['pdf_no_doi'] += 1
            continue
        page = resolve(doi, exact)
        if not page:
            stats['page_missing'] += 1
            unresolved.append((doi, rec['path']))
            continue
        stats['matched'] += 1
        if is_curated(page):
            stats['already_curated'] += 1
            continue
        stats['needs_curation'] += 1
        targets.append((doi, page, rec['path']))

    # 同一页面多份 PDF 只保留一份
    uniq = {}
    for doi, page, pdf in targets:
        uniq.setdefault(page, (doi, page, pdf))
    targets = list(uniq.values())
    stats['unique_pages_to_curate'] = len(targets)

    out = args.out or os.path.join(tempfile.gettempdir(), 'backfill_dois.txt')
    if not dry and targets:
        with io.open(out, 'w', encoding='utf-8', newline='\n') as fh:
            for doi, _page, _pdf in targets:
                fh.write(doi + '\n')

    print(json.dumps({
        'dry_run': dry,
        'stats': dict(stats),
        'out_doi_list': None if dry else out,
        'unresolved_sample': unresolved[:10],
    }, ensure_ascii=False, indent=1))

    if not dry and targets:
        lim = ['--dois', out]
        rc = subprocess.call([sys.executable, SCRIPT] + lim)
        print('deep_curate_all exit:', rc)


if __name__ == '__main__':
    main()
