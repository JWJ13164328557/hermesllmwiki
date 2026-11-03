# -*- coding: utf-8 -*-
"""主题标签回填：修 2026-11-03 体检发现的三个结构性问题。

问题
----
1. 入库时 `daily_full_pipeline.py` 硬写 `tags: [papers]`，之后由
   `batch_evidence_objects.py` 原样继承 → 全库 96.8% 的论文页无主题标签；
2. 证据页标签退化成 `metabolism`（宽桶）或 `papers`，`assign_themes` 判不出
   主题，77.7% 的证据"不属于任何八主题"；
3. 历史标签存在别名并存：`metabolism-np` / `epigenetics-gr` /
   `single-cell-spatial` 与规范名混用，同一主题在不同脚本里数出不同数字。

做法
----
* 以"论文标题 + 摘要（+ 证据 Claim）"为上下文，调用 themes.assign_themes；
* 论文页写规范 `themes: [...]`；
* 证据页追加规范主题标签（保留原标签，不删除，便于追溯）；
* 无法归属者写 `theme_status: out-of-scope`，**不再默认塞进 other**：
  八主题覆盖率的真实分母由此可算，报告不得再宣称"覆盖全库"。

用法
----
    python3 scripts/repair_theme_tags.py --dry-run
    python3 scripts/repair_theme_tags.py --apply
"""
import argparse
import collections
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import themes as th
from kb_paths import BASE

PAPERS_DIR = os.path.join(BASE, 'concepts', 'papers')
TOP_DIR = os.path.join(BASE, 'concepts')
EVIDENCE_DIR = os.path.join(BASE, 'evidence')


def _fm_split(text):
    if not text.startswith('---'):
        return '', text
    end = text.find('\n---', 3)
    if end < 0:
        return '', text
    return text[3:end], text[end:]


def _set_field(fm, key, value):
    pat = re.compile(r'^%s\s*:.*$' % re.escape(key), re.M)
    line = '%s: %s' % (key, value)
    if pat.search(fm):
        return pat.sub(line, fm, count=1)
    return fm.rstrip('\n') + '\n' + line + '\n'


def _get_field(fm, key):
    m = re.search(r'^%s\s*:\s*(.*)$' % re.escape(key), fm, re.M)
    return m.group(1).strip() if m else ''


def _parse_list(raw):
    raw = raw.strip()
    if raw.startswith('[') and raw.endswith(']'):
        raw = raw[1:-1]
    return [x.strip().strip('"\'') for x in raw.split(',') if x.strip()]


def paper_text(path):
    try:
        t = io.open(path, encoding='utf-8', errors='replace').read(8000)
    except OSError:
        return '', '', []
    fm, body = _fm_split(t)
    tags = _parse_list(_get_field(fm, 'tags'))
    m = re.search(r'^# (.+)$', body, re.M)
    title = m.group(1) if m else ''
    am = re.search(r'## 摘要\s*\n(.{0,2500}?)\n## ', body, re.S)
    abstract = am.group(1) if am else ''
    return title, abstract, tags


def evidence_text(path):
    try:
        t = io.open(path, encoding='utf-8', errors='replace').read(8000)
    except OSError:
        return None
    fm, body = _fm_split(t)
    tags = _parse_list(_get_field(fm, 'tags'))
    m = re.search(r'source:\s*"?\[\[([^\]]+)\]\]', fm)
    src = m.group(1) if m else ''
    cm = re.search(r'^## Claim\s*\n(.+?)(?=\n## |\Z)', body, re.M | re.S)
    claim = re.sub(r'\s+', ' ', cm.group(1)).strip() if cm else ''
    return {'fm': fm, 'body': body, 'tags': tags, 'source': src, 'claim': claim,
            'text': t}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--limit', type=int, default=0)
    args = ap.parse_args()
    dry = not args.apply

    # 1. 论文页：先建索引（证据页需要论文上下文）
    paper_files = []
    for d in (PAPERS_DIR, TOP_DIR):
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.endswith('.md'):
                paper_files.append(os.path.join(d, fn))
    paper_ctx = {}
    paper_tags = {}
    for p in paper_files:
        slug = os.path.basename(p)[:-3]
        title, abstract, tags = paper_text(p)
        paper_ctx[slug] = title + '\n' + abstract
        paper_tags[slug] = tags

    stats = collections.Counter()
    per_theme = collections.Counter()
    changed_papers = 0
    changed_evidence = 0

    for p in paper_files:
        slug = os.path.basename(p)[:-3]
        title, abstract, tags = paper_text(p)
        tset, basis = th.assign_themes(tags, title + '\n' + abstract)
        tset = th.filter_supported_themes(tset, title + '\n' + abstract)
        tset = set(list(tset)[:th.MAX_THEMES_PER_EVIDENCE])
        # 非研究页（更正/社论/会员表）没有主题归属，且不应携带任何主题标签
        if _get_field(_fm_split(io.open(p, encoding='utf-8', errors='ignore').read())[0],
                      'evidence_eligible') == 'false':
            tset, basis = set(), None
        try:
            raw = io.open(p, encoding='utf-8').read()
        except OSError:
            continue
        fm, body = _fm_split(raw)
        old = set(_parse_list(_get_field(fm, 'themes')))
        old_norm = {th.THEME_TAG_ALIASES.get(th.normalize_tag(x), th.normalize_tag(x))
                    for x in old if th.normalize_tag(x) != 'other'}
        ne = _get_field(fm, 'evidence_eligible') == 'false'
        if ne:
            new_raw, status = [], 'non-research'
        elif tset:
            new_raw = sorted(tset)
            status = 'mapped'
        else:
            new_raw = sorted(old_norm)
            status = 'out-of-scope' if not old_norm else 'mapped'
        if new_raw == sorted(old_norm) and _get_field(fm, 'theme_status') == status:
            stats['paper_unchanged'] += 1
            continue
        if ne:
            keep = [t for t in tags
                    if th.THEME_TAG_ALIASES.get(th.normalize_tag(t)) is None]
            if keep != tags:
                fm = _set_field(fm, 'tags', '[%s]' % ', '.join(keep))
        stats['paper_changed'] += 1
        for t in new_raw:
            per_theme[t] += 1
        if dry:
            continue
        fm2 = _set_field(fm, 'themes', '[%s]' % ', '.join(new_raw))
        fm2 = _set_field(fm2, 'theme_status', status)
        fm2 = _set_field(fm2, 'theme_basis', basis or 'none')
        tmp = p + '.tmp'
        io.open(tmp, 'w', encoding='utf-8', newline='\n').write('---' + fm2 + body)
        os.replace(tmp, p)
        changed_papers += 1

    # 2. 证据页
    ev_files = []
    if os.path.isdir(EVIDENCE_DIR):
        ev_files = [os.path.join(EVIDENCE_DIR, f) for f in sorted(os.listdir(EVIDENCE_DIR))
                    if f.endswith('.md')]
    for p in ev_files:
        rec = evidence_text(p)
        if rec is None:
            continue
        src = rec['source']
        ctx = paper_ctx.get(src, '')
        text = rec['claim'] + '\n' + ctx
        tset, basis = th.assign_themes(rec['tags'], text)
        tset = th.filter_supported_themes(tset, text)
        tset = set(list(tset)[:th.MAX_THEMES_PER_EVIDENCE])
        fm = rec['fm']
        cur = _parse_list(_get_field(fm, 'tags'))
        cur_norm = {th.normalize_tag(x) for x in cur}
        add = [t for t in sorted(tset) if t not in cur_norm]
        status = 'mapped' if tset else 'out-of-scope'
        already = (_get_field(fm, 'theme_status') == status and not add)
        if already:
            stats['ev_unchanged'] += 1
            continue
        stats['ev_changed'] += 1
        for t in add:
            per_theme[t] += 1
        if dry:
            continue
        new_tags = cur + add
        fm2 = _set_field(fm, 'tags', '[%s]' % ', '.join(new_tags))
        fm2 = _set_field(fm2, 'theme_status', status)
        fm2 = _set_field(fm2, 'theme_basis', basis or 'none')
        tmp = p + '.tmp'
        io.open(tmp, 'w', encoding='utf-8', newline='\n').write('---' + fm2 + rec['body'])
        os.replace(tmp, p)
        changed_evidence += 1
        if args.limit and changed_evidence >= args.limit:
            break

    print(json.dumps({
        'dry_run': dry,
        'papers_total': len(paper_files),
        'evidence_total': len(ev_files),
        'paper_would_change': stats['paper_changed'],
        'paper_changed': changed_papers,
        'evidence_would_change': stats['ev_changed'],
        'evidence_changed': changed_evidence,
        'per_theme': dict(per_theme),
    }, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
