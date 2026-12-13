#!/usr/bin/env python3
"""Validate real exports: style inheritance, content preservation and OOXML parts."""
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS = {'w': W, 'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math'}
Q = '{' + W + '}'


def read(path):
    with ZipFile(path) as z:
        assert z.testzip() is None, f'Invalid ZIP: {path}'
        parts = {n: z.read(n) for n in z.namelist()}
    for name, data in parts.items():
        if name.endswith(('.xml', '.rels')):
            ET.fromstring(data)
    return parts


def styles(parts):
    return {n.get(Q + 'styleId'): n for n in ET.fromstring(parts['word/styles.xml']).findall('w:style', NS)}


def validate_layout_styles(ss):
    sizes = [int(ss[sid].find('w:rPr/w:sz', NS).get(Q + 'val'))
             for sid in ['Title', *(f'Heading{i}' for i in range(1, 7))]]
    assert all(a > b for a, b in zip(sizes, sizes[1:])), sizes
    assert ss['BlockText'].find('w:pPr/w:pBdr/w:left', NS) is not None
    for sid in ('Quote', 'FootnoteBlockText'):
        assert ss[sid].find('w:basedOn', NS).get(Q + 'val') == 'BlockText'
    for sid in ('Hyperlink', 'FollowedHyperlink'):
        assert ss[sid].find('w:rPr/w:u', NS).get(Q + 'val') == 'single'
    assert ss['LinkedCode'].find('w:basedOn', NS).get(Q + 'val') == 'Hyperlink'
    assert ss['LinkedCode'].find('w:rPr/w:rFonts', NS).get(Q + 'ascii') == 'Consolas'
    assert ss['Table'].find('w:tblPr/w:jc', NS).get(Q + 'val') == 'center'
    for sid in ('Figure', 'CaptionedFigure', 'Caption', 'TableCaption', 'ImageCaption'):
        assert ss[sid].find('w:pPr/w:jc', NS).get(Q + 'val') == 'center', sid
    for sid in ('Caption', 'TableCaption', 'ImageCaption'):
        assert ss[sid].find('w:pPr/w:keepLines', NS) is not None, sid
    for sid in ('CaptionedFigure', 'TableCaption'):
        assert ss[sid].find('w:pPr/w:keepNext', NS) is not None, sid
    assert ss['Normal'].find('w:pPr/w:jc', NS).get(Q + 'val') == 'left'


def text(element):
    result = []
    for node in element.iter():
        if node.tag == Q + 't':
            result.append(node.text or '')
        elif node.tag == Q + 'br':
            result.append('\n')
        elif node.tag == Q + 'tab':
            result.append('\t')
    return ''.join(result)


def validate_export(path, reference):
    parts = read(path)
    ss = styles(parts)
    validate_layout_styles(ss)
    doc = ET.fromstring(parts['word/document.xml'])
    for sid in ['Normal', 'BodyText', 'FirstParagraph', 'SourceCode', 'VerbatimChar', 'Table', 'BlockText', 'Footer', 'CommentTok', 'KeywordTok', 'NormalTok']:
        assert sid in ss, f'Missing style: {sid}'
        # Pandoc may change document language; compare the actual typography only.
        for tag in ('w:color', 'w:rFonts', 'w:sz', 'w:shd'):
            actual = ss[sid].find('w:rPr/' + tag, NS)
            expected = reference[sid].find('w:rPr/' + tag, NS)
            assert (actual.attrib if actual is not None else None) == (expected.attrib if expected is not None else None), (sid, tag)
    for level in range(1, 10):
        assert ss[f'Heading{level}'].find('w:pPr/w:keepNext', NS) is not None
    assert doc.find('.//w:sectPr/w:pgSz', NS).get(Q + 'w') == '11906'
    assert doc.find('.//w:sectPr/w:footerReference', NS) is not None
    footers = [data for name, data in parts.items() if re.match(r'word/footer[^/]*\.xml$', name)]
    assert footers and any(b'PAGE' in data for data in footers)
    assert not any('vbaProject' in name for name in parts)
    assert not any(name.endswith(('.ttf', '.odttf', '.ttc')) for name in parts), 'Do not redistribute fonts'

    source = path.with_suffix('.md')
    if source.exists():
        expected = re.findall(r'^```[^\n]*\n(.*?)\n```', source.read_text(encoding='utf-8'), re.M | re.S)
        actual = [text(p) for p in doc.findall('.//w:p', NS) if (p.find('w:pPr/w:pStyle', NS) is not None and p.find('w:pPr/w:pStyle', NS).get(Q + 'val') == 'SourceCode')]
        assert actual == expected, f'Code content changed in {path.name}'
        assert '本页仅用于介绍模板' not in text(doc), 'Reference prose leaked into export'

    if path.stem != 'standard':
        assert doc.find('.//m:oMath', NS) is not None, 'Missing editable math'
        assert any(name.startswith('word/media/') for name in parts), 'Missing embedded figure'
    else:
        assert all(node.get(Q + 'val') == '000000' for s in ss.values() for node in s.findall('.//w:color', NS)), 'Standard text must be black'
    assert doc.find('.//w:footnoteReference', NS) is not None
    assert doc.find('.//w:hyperlink/w:r/w:rPr/w:rStyle[@w:val="Hyperlink"]', NS) is not None
    if path.stem == 'style-coverage':
        assert doc.find('.//w:hyperlink/w:r/w:rPr/w:rStyle[@w:val="LinkedCode"]', NS) is not None
    for table in doc.findall('.//w:tbl', NS):
        width = table.find('w:tblPr/w:tblW', NS)
        assert (width.get(Q + 'type'), width.get(Q + 'w')) == ('pct', '5000')
        first = table.find('w:tr', NS)
        assert first.find('w:trPr/w:tblHeader', NS) is not None, 'Missing repeating header'
    print(f'PASS {path.relative_to(ROOT)}: styles, code text, semantic structure, header rows, page field')


def main():
    reference = styles(read(ROOT / 'templates/tech.docx'))
    validate_layout_styles(reference)
    for name in ('technical-blog', 'style-coverage'):
        validate_export(ROOT / f'examples/{name}.docx', reference)
    standard = styles(read(ROOT / 'templates/standard.docx'))
    validate_layout_styles(standard)
    validate_export(ROOT / 'examples/standard.docx', standard)


if __name__ == '__main__':
    main()
