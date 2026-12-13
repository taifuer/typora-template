#!/usr/bin/env python3
"""Generate standalone Typora themes from Quietype's shared layout."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'build/themes'
PALETTES = {
    # CSS variable: (Teal, Slate)
    'primary-color':          ('216d70', '435569'),
    'tl-hover':               ('155456', '2e3d50'),
    'tl-quote-border':        ('679795', '94a1ae'),
    'tl-quote-bg':            ('f4f8f8', 'f5f7f9'),
    'tl-quote-text':          ('43575e', '455463'),
    'tl-quote-nested':        ('afc6c5', 'bfc9d2'),
    'tl-table-head':          ('eaf2f2', 'edf1f5'),
    'tl-table-rule':          ('b8cdcd', 'c2ccd4'),
    'tl-node-bg':             ('edf5f3', 'f1f4f6'),
    'tl-node-line':           ('80aaa4', '94a1ae'),
    'tl-underline':           ('87aaa7', '9ba7b0'),
    'side-bar-bg-color':      ('f6f8f8', 'f6f7f8'),
    'active-file-bg-color':   ('e7f0ef', 'e6ebf0'),
    'active-file-text-color': ('234e50', '364658'),
    'item-hover-bg-color':    ('eef3f2', 'edf0f3'),
    'select-text-bg-color':   ('d9eeea', 'dee5ed'),
    'select-text-font-color': ('203c3d', '283544'),
}


def main():
    source = ROOT / 'quietype.css'
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / source.name).write_bytes(source.read_bytes())
    for index, (name, label) in enumerate([('Teal', '青绿'), ('Slate', '石板灰')]):
        css = source.read_text(encoding='utf-8').replace('Quietype', f'Quietype {name}').replace('墨蓝', label)
        for key, colors in PALETTES.items():
            css, count = re.subn(rf'--{key}: #[0-9a-f]{{6}};', f'--{key}: #{colors[index]};', css)
            if count != 1:
                raise ValueError(f'Expected one declaration of --{key}')
        (OUTPUT / f'quietype-{name.lower()}.css').write_bytes(css.encode('utf-8'))


if __name__ == '__main__':
    main()
