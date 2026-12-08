"""Regenerate MANIFEST.sha256 from the files tracked by git (``--check`` only reports drift)."""
import argparse,hashlib,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];NAME='MANIFEST.sha256'

def expected():
    files=subprocess.run(['git','ls-files','-z'],cwd=R,capture_output=True,check=True).stdout.decode('utf-8').split('\0')
    lines=[]
    for f in sorted((f for f in files if f and f!=NAME),key=lambda s:s.encode('utf-8')):
        p=R/f
        if p.is_file():lines.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {f}\n')
    return ''.join(lines)

def drift():
    want=expected();have=(R/NAME).read_text(encoding='utf-8') if (R/NAME).exists() else ''
    w=dict(reversed(l.split('  ',1)) for l in want.splitlines());h=dict(reversed(l.split('  ',1)) for l in have.splitlines())
    return sorted(k for k in set(w)|set(h) if w.get(k)!=h.get(k)),want

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--check',action='store_true');a=ap.parse_args()
    changed,want=drift()
    if a.check:
        if changed:print('MANIFEST.sha256 is stale for: '+', '.join(changed));sys.exit(1)
        print('MANIFEST.sha256 is current');sys.exit(0)
    (R/NAME).write_text(want,encoding='utf-8');print(f'MANIFEST.sha256 written ({len(want.splitlines())} files; {len(changed)} changed)')
