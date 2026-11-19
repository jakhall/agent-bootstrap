"""Apply anchored text edits to several files, all or nothing.

Usage: python apply-edits.py <spec.json> [--dry-run]

The spec is a JSON list of {"file": path, "old": text, "new": text, "count": n?}.
Every "old" anchor must occur exactly once (or exactly "count" times) in its file,
after the edits listed before it for that file. Nothing is written unless every
anchor matches. CRLF files keep CRLF: anchors and replacements are written with LF
and converted to the file's line ending.
"""
import json
import sys
from pathlib import Path


def load(path):
    raw = path.read_bytes().decode('utf-8')
    crlf = '\r\n' in raw
    return raw.replace('\r\n', '\n') if crlf else raw, crlf


def main(argv):
    args = [a for a in argv if not a.startswith('--')]
    dry_run = '--dry-run' in argv
    if len(args) != 1:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    spec_path = Path(args[0])
    spec = json.loads(spec_path.read_text(encoding='utf-8'))
    if not isinstance(spec, list) or not spec:
        print('apply-edits: the spec must be a non-empty JSON list', file=sys.stderr)
        return 2

    files = {}
    failures = []
    for index, edit in enumerate(spec, 1):
        path = Path(edit['file']).resolve()
        if path not in files:
            if not path.exists():
                failures.append(f'#{index} {path}: file not found')
                continue
            text, crlf = load(path)
            files[path] = {'text': text, 'crlf': crlf, 'edits': 0}
        state = files[path]
        old = edit['old'].replace('\r\n', '\n')
        new = edit['new'].replace('\r\n', '\n')
        expected = edit.get('count', 1)
        found = state['text'].count(old)
        if found != expected:
            failures.append(f'#{index} {path}: anchor found {found} times, expected {expected}: {old[:60]!r}')
            continue
        state['text'] = state['text'].replace(old, new)
        state['edits'] += 1

    if failures:
        print('apply-edits: nothing written, these anchors did not match:', file=sys.stderr)
        for line in failures:
            print('  ' + line, file=sys.stderr)
        return 1

    for path, state in files.items():
        text = state['text'].replace('\n', '\r\n') if state['crlf'] else state['text']
        if not dry_run:
            path.write_bytes(text.encode('utf-8'))
        ending = 'CRLF' if state['crlf'] else 'LF'
        verb = 'would edit' if dry_run else 'edited'
        print(f'apply-edits: {verb} {path} ({state["edits"]} edit(s), {ending})')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
