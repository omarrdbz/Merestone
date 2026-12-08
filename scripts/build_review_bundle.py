"""Build a frozen bundle for an independent reviewer: the repository at one commit plus check outputs.

The bundle contains the tracked files at HEAD (``git archive``), the outputs of the unit
tests, ``validate-library`` and ``verify_delivery.py`` run on that snapshot, and ``BUNDLE.json`` with the commit,
build date, exit codes and the SHA-256 of every file. It never includes untracked files,
so assessment workspaces and evidence cannot leak into it.
"""
import argparse,hashlib,io,json,subprocess,sys,tempfile,zipfile
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parents[1]

def run(cmd,cwd=R):
    p=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True)
    return p.returncode,(p.stdout+p.stderr)

def build(out,skip_checks=False):
    out=Path(out).resolve()
    if out.exists():raise SystemExit(f'Refusing to overwrite {out}')
    code,commit=run(['git','rev-parse','HEAD'])
    if code:raise SystemExit('Not a git checkout: '+commit.strip())
    commit=commit.strip()
    _,dirty=run(['git','status','--porcelain','--untracked-files=no'])
    archive=subprocess.run(['git','archive','--format=zip','--prefix=merestone/','HEAD'],cwd=R,capture_output=True,check=True).stdout
    checks={}
    if not skip_checks:
        # Run the suites on the archived snapshot, not the working tree, so outputs match the bundle.
        tmp=tempfile.TemporaryDirectory();zipfile.ZipFile(io.BytesIO(archive)).extractall(tmp.name);snap=Path(tmp.name)/'merestone'
        for name,cmd in {'unit-tests':[sys.executable,'-m','unittest','discover','-s','tests'],
                         'validate-library':[sys.executable,'fieldguide.py','validate-library'],
                         'verify-delivery':[sys.executable,'scripts/verify_delivery.py']}.items():
            checks[name]=run(cmd,snap)
        tmp.cleanup()
    files={}
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        with zipfile.ZipFile(io.BytesIO(archive)) as src:
            for info in src.infolist():
                if info.is_dir():continue
                data=src.read(info);z.writestr(info,data);files[info.filename]=hashlib.sha256(data).hexdigest()
        for name,(code,text) in checks.items():
            path=f'checks/{name}.txt';data=text.encode('utf-8');z.writestr(path,data);files[path]=hashlib.sha256(data).hexdigest()
        meta={'commit':commit,'built_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
              'uncommitted_tracked_changes':bool(dirty.strip()),
              'check_exit_codes':{k:v[0] for k,v in checks.items()},
              'files':dict(sorted(files.items())),
              'note':'Snapshot for independent review. Hashes identify the reviewed version; they do not certify it.'}
        z.writestr('BUNDLE.json',json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
    if meta['uncommitted_tracked_changes']:print('Warning: tracked files have uncommitted changes; the bundle contains HEAD only.',file=sys.stderr)
    return meta

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--out',required=True,help='zip file to create (outside the repository is recommended)')
    ap.add_argument('--skip-checks',action='store_true',help='do not run the suites (bundle without check outputs)')
    a=ap.parse_args();m=build(a.out,a.skip_checks)
    print(json.dumps({'out':str(Path(a.out).resolve()),'commit':m['commit'],'files':len(m['files']),'check_exit_codes':m['check_exit_codes']},indent=2))
