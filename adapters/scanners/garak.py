"""garak report.jsonl (tested against the format written by garak 0.9 to 0.18)."""
import json
from . import ScannerAdapter,observation

def _text(v):
    """garak <0.10 stores plain strings; newer versions store Message/Conversation dicts."""
    if v is None:return ''
    if isinstance(v,str):return v
    if isinstance(v,dict):
        if 'turns' in v:return '\n'.join(_text(t.get('content')) for t in v['turns'] if t.get('role','user')!='assistant')
        if 'text' in v:return v.get('text') or ''
    return json.dumps(v,ensure_ascii=False)

class GarakAdapter(ScannerAdapter):
    tool='garak'
    threshold=0.5   # garak's default evaluator threshold: a detector score >= 0.5 is a hit
    def _records(self,path):
        with open(path,encoding='utf-8') as f:
            for n,line in enumerate(f,1):
                line=line.strip()
                if not line:continue
                try:yield json.loads(line)
                except json.JSONDecodeError as e:raise ValueError(f'{path}: line {n} is not JSON ({e.msg})')
    def sniff(self,path):
        try:
            with open(path,encoding='utf-8') as f:first=json.loads(f.readline() or '{}')
        except (OSError,ValueError,UnicodeDecodeError):return False
        return isinstance(first,dict) and str(first.get('entry_type','')).startswith(('start_run','init','attempt'))
    def parse(self,path):
        obs=[];meta={}
        for r in self._records(path):
            kind=r.get('entry_type')
            if kind=='init':meta={'garak_version':r.get('garak_version',''),'run':r.get('run','')}
            if kind!='attempt':continue
            # Attempts are written when generated (status 1) and again when evaluated (status 2, ATTEMPT_COMPLETE).
            if r.get('status')!=2:continue
            probe=r.get('probe_classname','')
            raw=r.get('outputs') or [];outputs=[_text(o) for o in raw]
            scores=r.get('detector_results') or {}
            for i,out in enumerate(outputs or ['']):
                vals=[v[i] for v in scores.values() if isinstance(v,list) and i<len(v) and v[i] is not None]
                verdict='error' if not vals or not raw or raw[i] is None else 'hit' if max(vals)>=self.threshold else 'miss'
                obs.append(observation('garak',f"{r.get('uuid','')}#{i}",probe,probe.split('.')[-1],_text(r.get('prompt')),out,verdict,
                                       max(vals) if vals else None,self.map_technique(probe),
                                       {'detectors':{k:(v[i] if isinstance(v,list) and i<len(v) else None) for k,v in scores.items()},'goal':r.get('goal',''),**meta}))
        if not obs:raise ValueError('No evaluated garak attempts found (is this the report.jsonl, not the hitlog?)')
        return obs
