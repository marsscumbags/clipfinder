"""Check fresh install and legacy single-file updates with embedded Python."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

dist = Path(sys.argv[1]).resolve()
bundle = Path(sys.argv[2]).resolve()
probe = """
import runpy, sys, pathlib
base = pathlib.Path(sys.argv[1]).resolve()  # Windows TEMP can use an 8.3 alias
sys.path.insert(0,sys.argv[2])
app = runpy.run_path(str(base/'clipfinder.py'),run_name='smoke')
import premium_ai, story_edit, thumbnail_maker
for mod in [premium_ai,story_edit,thumbnail_maker]:
    expected = base if base.name == 'installer' else base/'ClipFinder'/'features'/sys.argv[3]
    assert pathlib.Path(mod.__file__).parent.samefile(expected), mod.__file__
assert app['APP_VERSION'] == sys.argv[3]
assert app['TUTORIAL_STEPS'] and app['App'] and story_edit.TikTokReview and premium_ai.Engine
print('Startup imports OK',app['APP_VERSION'],base)
"""
with tempfile.TemporaryDirectory() as tmp:
    for case in ('installer', 'update'):
        base = Path(tmp)/case
        base.mkdir()
        files = ('clipfinder','premium_ai','story_edit','thumbnail_maker') if case=='installer' else ('clipfinder',)
        for name in files:
            path = dist/(name+'.py') if case=='installer' else bundle
            (base/path.name).write_bytes(path.read_bytes())
        if case=='update':
            (base/'story_edit.py').write_text("raise RuntimeError('Old module loaded')")
        env = dict(os.environ, LOCALAPPDATA=str(base))
        subprocess.run([sys.executable,'-B','-c',probe,str(base),str(dist/'pkgs'),sys.argv[3]],
                       env=env,cwd=base,timeout=100,check=True)
