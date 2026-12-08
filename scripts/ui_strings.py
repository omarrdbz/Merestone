"""List the interface strings that need a translation, and check ui/i18n/<lang>.json.

The web interface (ui/app.html) marks translatable text three ways:
  L`text ${expr} text`   a template; its key is the text with {0}, {1}... for each ${...}
  tr('text')             a plain string translated where it is used
  N('text')              a string kept in a table and passed to tr() later
The local server (ui_server.py) translates its own descriptions (capabilities, evidence kinds,
trust changes, activities, the interview, readiness items, report labels and API errors) with
the same table, falling back to the report and catalog translations (i18n.py).

  python scripts/ui_strings.py --lang es            # report missing and orphan keys
  python scripts/ui_strings.py --lang es --missing  # print missing keys as JSON (to translate)
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / 'ui' / 'app.html'
SCRIPT = re.compile(r'<script nonce="__NONCE__">([\s\S]*?)</script>')
PLAIN = re.compile(r"""(?<![\w$.])(?:tr|N)\((['"])((?:\\.|(?!\1).)*)\1\)""")
ESC = {'n': '\n', 't': '\t', '\\': '\\', '`': '`', '$': '$', "'": "'", '"': '"'}
PLACEHOLDER = re.compile(r'\{(\d+|[a-z_]+)\}')


def _cook(raw: str) -> str:
    return re.sub(r'\\(.)', lambda m: ESC.get(m.group(1), m.group(1)), raw)


def _skip_string(src: str, i: int) -> int:
    """i is at a quote; return the index after the closing quote."""
    q = src[i]; i += 1
    while src[i] != q:
        i += 2 if src[i] == '\\' else 1
    return i + 1


def _skip_template(src: str, i: int) -> int:
    """i is at a backtick; return the index after the closing backtick (nested ${...} included)."""
    i += 1
    while src[i] != '`':
        if src[i] == '\\': i += 2; continue
        if src.startswith('${', i): i = _skip_expr(src, i + 2); continue
        i += 1
    return i + 1


def _skip_expr(src: str, i: int) -> int:
    """i is just after ${; return the index after the matching }."""
    depth = 1
    while True:
        c = src[i]
        if c in '\'"': i = _skip_string(src, i); continue
        if c == '`': i = _skip_template(src, i); continue
        if c == '/' and src.startswith('//', i): i = src.index('\n', i); continue
        if c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0: return i + 1
        i += 1


def _template_key(src: str, i: int) -> tuple[str, int]:
    """i is at the backtick of L`...`; return (key, end)."""
    i += 1; parts, n, buf = [], 0, ''
    while src[i] != '`':
        if src[i] == '\\': buf += src[i:i + 2]; i += 2; continue
        if src.startswith('${', i):
            parts.append(_cook(buf) + '{%d}' % n); n += 1; buf = ''
            i = _skip_expr(src, i + 2); continue
        buf += src[i]; i += 1
    parts.append(_cook(buf))
    return ''.join(parts), i + 1


def client_keys(source: str | None = None) -> list[str]:
    js = SCRIPT.search(source if source is not None else APP.read_text(encoding='utf-8')).group(1)
    keys = []
    for m in re.finditer(r'(?<![\w$.])L`', js):
        key, _ = _template_key(js, m.end() - 1)
        keys.append(key)
    for m in PLAIN.finditer(js):
        keys.append(_cook(m.group(2)))
    return list(dict.fromkeys(k for k in keys if k.strip()))


def server_keys() -> list[str]:
    sys.path.insert(0, str(ROOT))
    import ui_server
    return list(dict.fromkeys(ui_server.translatable_strings()))


def table(lang: str) -> dict:
    p = ROOT / 'ui' / 'i18n' / f'{lang}.json'
    return json.loads(p.read_text(encoding='utf-8'))['strings'] if p.is_file() else {}


def placeholders(s: str) -> list[str]:
    return sorted(PLACEHOLDER.findall(s))


def check(lang: str) -> dict:
    """Missing translations, orphan keys and placeholder mismatches for one language."""
    sys.path.insert(0, str(ROOT))
    import i18n
    t = table(lang)
    fallback = dict(i18n.table(lang)); fallback.update(i18n.UI.get(lang, {}))
    client, server = client_keys(), server_keys()
    missing = [k for k in client if k not in t] + [k for k in server if k not in t and k not in fallback]
    used = set(client) | set(server)
    orphans = [k for k in t if k not in used]
    bad = [k for k, v in t.items() if placeholders(k) != placeholders(v)]
    return {'client': len(client), 'server': len(server), 'missing': list(dict.fromkeys(missing)), 'orphans': orphans, 'placeholders': bad}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--lang', default='es'); ap.add_argument('--missing', action='store_true')
    a = ap.parse_args(argv)
    r = check(a.lang)
    if a.missing:
        print(json.dumps(r['missing'], ensure_ascii=False, indent=1)); return 0
    print(json.dumps({k: (v if isinstance(v, int) else len(v)) for k, v in r.items()}))
    for k in ('missing', 'orphans', 'placeholders'):
        for s in r[k][:20]: print(f'{k}: {s[:110]!r}')
    return 1 if r['missing'] or r['orphans'] or r['placeholders'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
