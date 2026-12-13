#!/usr/bin/env python3
"""Render paired Markdown/Word screenshots for the README."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from build import ROOT, native_path, run

# Only the comparison images use Quietype. DOCX export is independent of CSS.
THEME = ROOT.parent / 'themes/quietype/quietype.css'
PAGE = '''
html { font-size: 21px; }
body { max-width: 980px; margin: 74px auto; padding: 0; }
#write { padding: 0; }
#write header { text-align: left; margin-bottom: 1.3rem; }
#write h1.title { font-size: 2.3rem; margin: 0 0 .4rem; }
#write p.subtitle { font-size: 1.2rem; margin: 0 0 .6rem; }
#write p.author, #write p.date { color: var(--tl-muted); font-size: .9rem; margin: 0; }
'''


def markdown_excerpt(name):
    source = (ROOT / f'examples/{name}.md').read_text(encoding='utf-8')
    end = '\n> 引用内容' if name == 'standard' else '\n# 用代码表达边界'
    return source[:source.index(end)] + '\n'


def render_markdown(pandoc, browser, name, folder, font_dir):
    # Use the real sample content; the preview is HTML, not a simulated editor UI.
    html = run(pandoc, ['-f', 'markdown', '-t', 'html5', '--standalone', '--mathml',
        '--self-contained', '--metadata', f'pagetitle={name}', '--resource-path',
        native_path(ROOT / 'examples', pandoc)], markdown_excerpt(name).encode()).decode('utf-8')
    theme = THEME.read_text(encoding='utf-8')
    if font_dir:
        for family, weight, filename in [('Microsoft YaHei', 400, 'msyh.ttc'),
                ('Microsoft YaHei', 600, 'msyhbd.ttc'), ('Consolas', 400, 'consola.ttf')]:
            url = (font_dir / filename).resolve(strict=True).as_uri()
            theme += f'@font-face {{ font-family: "{family}"; font-weight: {weight}; src: url("{url}"); }}'
    html = html.replace('</head>', f'<style>{theme}\n{PAGE}</style></head>')
    html = html.replace('<body>', '<body><main id="write">').replace('</body>', '</main></body>')
    source = folder / f'{name}.html'
    source.write_text(html, encoding='utf-8')
    output = ROOT / f'previews/{name}-markdown.png'
    with tempfile.TemporaryDirectory(prefix='preview-browser-', dir=folder) as profile:
        args = [browser, '--headless', '--disable-gpu', '--hide-scrollbars',
            '--no-first-run', '--disable-background-networking', '--disable-extensions',
            '--allow-file-access-from-files', '--timeout=5000',
            '--window-size=1200,1698', '--force-device-scale-factor=1',
            '--virtual-time-budget=2000', f'--user-data-dir={profile}',
            f'--screenshot={output}', source.as_uri()]
        if hasattr(os, 'geteuid') and os.geteuid() == 0:
            args.insert(1, '--no-sandbox')
        subprocess.run(args, check=True, capture_output=True, timeout=30)
    print(f'{output.relative_to(ROOT)}: Markdown preview')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pandoc', default=shutil.which('pandoc'))
    parser.add_argument('--browser', default=shutil.which('chromium') or shutil.which('google-chrome'))
    parser.add_argument('--font-dir', type=Path, help='Local Windows fonts for Markdown previews')
    args = parser.parse_args()
    if not args.pandoc or not args.browser:
        parser.error('Provide --pandoc and --browser (Chromium/Chrome), or put them on PATH.')
    renderer = shutil.which('pdftoppm')
    if renderer is None:
        raise SystemExit('Install Poppler and put pdftoppm on PATH.')
    folder = ROOT / 'build/previews'
    folder.mkdir(parents=True, exist_ok=True)
    for name in ('standard', 'technical-blog'):
        render_markdown(args.pandoc, args.browser, name, folder, args.font_dir)
        source = ROOT / 'previews' / f'{name}.pdf'
        output = source.with_suffix('')
        subprocess.run([renderer, '-f', '1', '-l', '1',
            '-scale-to-x', '1200', '-scale-to-y', '-1', '-png', '-singlefile',
            str(source), str(output)], check=True)
        print(f'{output.with_suffix(".png").relative_to(ROOT)}: Word PDF page 1')


if __name__ == '__main__':
    main()
