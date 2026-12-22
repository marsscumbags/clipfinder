"""Make an offline update for the single-file updater in earlier ClipFinder releases."""
import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = ('premium_ai', 'story_edit', 'thumbnail_maker')


def build(dest, sync=False):
    app = ROOT / 'clipfinder.py'
    text = app.read_text('utf8')
    sources = {n: (ROOT / (n+'.py')).read_text('utf8') for n in MODULES}
    hashes = {n: hashlib.sha256(s.encode('utf8')).hexdigest() for n,s in sources.items()}
    start = text.index('_FEATURE_HASHES = ')
    end = text.index('_FEATURE_SOURCES = None', start)
    manifest = '_FEATURE_HASHES = {\n' + ''.join(f'    {n!r}: {h!r},\n' for n,h in hashes.items()) + '}\n'
    if text[start:end] != manifest:
        if not sync:
            raise SystemExit('Feature files changed. Run python tools/build_update.py --sync and commit clipfinder.py.')
        text = text[:start]+manifest+text[end:]
        app.write_bytes(text.encode('utf8'))
    # Release assets carry the exact UTF-8 sources. Old clients can replace and roll
    # back one file and need no network on restart. Tag-only clients use the manifest.
    bundle = text.replace('_FEATURE_SOURCES = None', '_FEATURE_SOURCES = '+repr(sources), 1)
    compile(bundle, 'clipfinder.py', 'exec')
    dest.mkdir(exist_ok=True, parents=True)
    (dest/'clipfinder.py').write_bytes(bundle.encode('utf8'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--sync', action='store_true')
    parser.add_argument('--out', type=Path, default=ROOT/'build'/'update')
    args = parser.parse_args()
    build(args.out, args.sync)
