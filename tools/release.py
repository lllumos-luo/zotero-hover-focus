"""Build and verify locally. Never publishes to GitHub."""
from pathlib import Path
import json
import subprocess
import sys
import zipfile

root = Path(__file__).resolve().parents[1]
def run(*args):
    subprocess.run(args, cwd=root, check=True)

for script in sorted((root / 'src').glob('*.js')):
    run('node', '--check', script)
run(sys.executable, 'tools/build.py')
run('node', '--test', *sorted((root / 'tests').glob('*.test.cjs')))
version = json.loads((root / 'src/manifest.json').read_text(encoding='utf-8'))['version']
out = root / 'dist' / f'hover-focus-source-{version}.zip'
files = ['README.md', 'README.zh-CN.md', 'LICENSE', 'CHANGELOG.md', '.gitignore', 'updates.json']
for pattern in ['src/*.js', 'src/icon.svg', 'src/manifest.json', 'tests/*.test.cjs',
                'docs/*.md', 'docs/preview-*.png', 'tools/*.py', 'tools/preview.html']:
    files.extend(p.relative_to(root) for p in sorted(root.glob(pattern)))
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as archive:
    for name in files:
        archive.write(root / name, Path('Zotero-Hover-Focus') / name)
print(out)
