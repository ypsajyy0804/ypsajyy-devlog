#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""present/ai-infra/daily/*.md -> *.docx

渲染器复用 present/daily/_make.py，不复制那 400 行。
用法与它一致:
    python3 present/ai-infra/daily/_make.py
    python3 present/ai-infra/daily/_make.py 2026-11-30
"""

import datetime
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RENDERER = os.path.abspath(os.path.join(HERE, '..', '..', 'daily', '_make.py'))

_spec = importlib.util.spec_from_file_location('devlog_daily_make', RENDERER)
_render = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_render)

NAME_RE = re.compile(r'^(\d{4}-\d{2}-\d{2})\.md$')


def main(argv):
    force = '--force' in argv
    only = []
    for a in argv[1:]:
        if a.startswith('--'):
            continue
        base = os.path.basename(a)
        if not base.endswith('.md'):
            base += '.md'
        only.append(base)

    made, skipped = [], []
    for name in sorted(os.listdir(HERE)):
        m = NAME_RE.match(name)
        if not m:
            continue
        if only and name not in only:
            continue
        md_path = os.path.join(HERE, name)
        docx_path = os.path.splitext(md_path)[0] + '.docx'
        if (os.path.exists(docx_path) and not force
                and os.path.getmtime(docx_path) >= os.path.getmtime(md_path)):
            skipped.append(name)
            continue
        dt = datetime.date(*map(int, m.group(1).split('-')))
        _render.build(md_path, dt)
        made.append(name)

    for n in made:
        print('  generated  %s.docx' % os.path.splitext(n)[0])
    for n in skipped:
        print('  up-to-date %s.docx' % os.path.splitext(n)[0])
    if not made and not skipped:
        print('  (present/ai-infra/daily/ 下没有 YYYY-MM-DD.md)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
