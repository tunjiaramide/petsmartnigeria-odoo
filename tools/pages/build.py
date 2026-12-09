"""Build the client's content pages.

    python tools/pages/build.py            # every page in tools/pages/content/
    python tools/pages/build.py faq legal  # only these keys

Each content/<key>.py defines PAGE = dict(url=..., name=..., seo_title=..., description=...,
page_class=..., body=<xhtml built with kit.py helpers>). Output goes to
petmart_theme/data/pages/<key>.xml and is checked to be well-formed XML. New files must
also be listed under 'data' in petmart_theme/__manifest__.py.
"""
import importlib.util
import pathlib
import sys
import xml.dom.minidom

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'petmart_theme' / 'data' / 'pages'
sys.path.insert(0, str(HERE))
import kit  # noqa: E402


def build(path):
    spec = importlib.util.spec_from_file_location('content_' + path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    p = mod.PAGE
    xml_text = kit.page_xml(path.stem, p['url'], p['name'], p['seo_title'], p['description'], p['body'], p.get('page_class', ''))
    xml.dom.minidom.parseString(xml_text.encode('utf-8'))  # raises on malformed XHTML
    out = OUT / (path.stem + '.xml')
    out.write_text(xml_text, encoding='utf-8')
    print('built', out.relative_to(HERE.parents[1]))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    keys = sys.argv[1:]
    for f in sorted((HERE / 'content').glob('*.py')):
        if not keys or f.stem in keys:
            build(f)
