"""Offline checks for the Markdown and OPML conventions in this repository."""

import argparse
import html
import posixpath
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r'\]\(\s*(<[^>]+>|(?:[^()\s]|\([^()]*\))+)(?:\s+"[^"]*")?\s*\)')
ANCHOR = re.compile(r"""<a\b[^>]*?\s(?:name|id)=["']([^"']+)["']""", re.I)
ATTR = re.compile(r"""\b(?:href|src)=["']([^"']+)["']""", re.I)


def lines(source):
    fence = None
    for number, line in enumerate(source.splitlines(), 1):
        if fence:
            if re.fullmatch(fence + r'\s*', line.strip()):
                fence = None
        elif match := re.match(r'^ {0,3}(`{3,}|~{3,})', line):
            fence = match[1] + '+'
        else:
            yield number, line.strip()


def anchors(rows):
    explicit, headings = set(), set()
    for _, line in rows:
        explicit.update(ANCHOR.findall(line))
        if not re.match(r'^#{1,6}\s', line):
            continue
        title = re.sub(r'\s+#+$', '', line.lstrip('#').strip())
        title = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', title)
        title = html.unescape(re.sub(r'<[^>]+>', '', title)).lower()
        # GitHub removes emoji symbols but keeps marks such as U+FE0F.
        base = ''.join(c for c in title if c in ' _-' or
                       unicodedata.category(c)[0] in 'LMN').replace(' ', '-')
        slug = base
        suffix = 0
        while slug in headings:
            suffix += 1
            slug = f'{base}-{suffix}'
        headings.add(slug)
    return explicit | headings


def markdown(docs, files):
    pages = {name: list(lines(source)) for name, source in docs.items()}
    ids = {name: anchors(rows) for name, rows in pages.items()}
    for name, rows in pages.items():
        seen = {}
        for number, line in rows:
            where = f'{name}:{number}'
            if not line.startswith('|'):
                seen.clear()
            else:
                resource = LINK.search(line.split('|', 2)[1])
                if resource:
                    url = resource[1].strip('<>').rstrip('/')
                    if url in seen:
                        yield f'{where}: duplicate resource {url} (line {seen[url]})'
                    seen[url] = number
            line = re.sub(r'`[^`]*`', '', line)
            for target in LINK.findall(line) + ATTR.findall(line):
                target = html.unescape(target.strip('<>'))
                if re.match(r'^(?:[a-zA-Z][\w+.-]*:|//)', target):
                    continue
                path, _, fragment = target.partition('#')
                path = unquote(path.partition('?')[0])
                if path.startswith('/'):
                    page = posixpath.normpath(path.lstrip('/'))
                elif path:
                    page = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
                else:
                    page = name
                if page not in files:
                    yield f'{where}: missing file {target}'
                elif fragment and page in ids and unquote(fragment) not in ids[page]:
                    yield f'{where}: missing anchor {target}'


def opml(source):
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        yield f'invalid XML: {exc}'
        return
    body = root.find('body')
    if root.tag != 'opml' or len(root.findall('body')) != 1 or len(body) != 4:
        yield 'expected an OPML body with four folders'
        return
    folders, urls = set(), set()
    for folder in body:
        name = folder.get('text', '').strip()
        if (folder.tag != 'outline' or not name or name in folders or
                'xmlUrl' in folder.attrib or not len(folder)):
            yield f'invalid or empty folder {name!r}'
        folders.add(name)
        for feed in folder:
            url = feed.get('xmlUrl', '')
            if (feed.tag != 'outline' or len(feed) or feed.get('type') != 'rss'
                    or not feed.get('text', '').strip()):
                yield f'{name}: invalid feed outline {url}'
            try:
                parts = urlsplit(url)
                valid = (parts.scheme == 'https' and parts.hostname and
                         parts.username is None and parts.port != 0 and
                         not re.search(r'[\s\\]', url))
            except ValueError:
                valid = False
            if not valid:
                yield f'{name}: invalid HTTPS feed {url!r}'
                continue
            key = parts._replace(netloc=parts.netloc.lower(), fragment='').geturl()
            if key in urls:
                yield f'{name}: duplicate feed {url}'
            urls.add(key)


def self_test():
    row = '| [item](https://example.org) | description |\n'
    docs = {'a.md': '## 🛡️ A & B\n<a id="top"></a>\n' + row + '\n' + row,
            'b.md': '[ok](a.md#%EF%B8%8F-a--b) [top](a.md#top)'}
    assert not list(markdown(docs, docs))
    docs['a.md'] += row
    docs['b.md'] += ' [bad](a.md#-a--b) [missing](missing.md)'
    errors = list(markdown(docs, docs))
    assert len(errors) == 3 and all(any(word in e for e in errors)
                                    for word in ('duplicate', 'missing anchor', 'missing file'))
    folders = [f'<outline text="{i}"><outline text="feed" type="rss" '
               f'xmlUrl="https://example.org/{i}"/></outline>' for i in range(4)]
    xml = '<opml><body>' + ''.join(folders) + '</body></opml>'
    assert not list(opml(xml))
    for bad in ('<', xml.replace(folders[0], ''), xml.replace('https:', 'http:'),
                xml.replace('org/1', 'org/0'), xml.replace('example.org', '')):
        assert list(opml(bad))
    print('Self-tests passed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    if parser.parse_args().self_test:
        return self_test()
    root = Path(__file__).resolve().parents[1]
    files = {p.relative_to(root).as_posix() for p in root.rglob('*')
             if '.git' not in p.parts and p.is_file() and not p.is_symlink()}
    docs = {name: (root / name).read_text(encoding='utf-8-sig')
            for name in sorted(files) if name.endswith('.md')}
    errors = list(markdown(docs, files))
    if 'feeds.opml' in files:
        errors.extend(f'feeds.opml: {e}' for e in opml((root / 'feeds.opml').read_bytes()))
    else:
        errors.append('missing feeds.opml')
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print(f'Checked {len(docs)} Markdown files and feeds.opml offline')
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
