"""promptfoo results JSON (``promptfoo eval -o results.json``; summary version 2 or 3)."""
import json
from . import ScannerAdapter,observation

def _out(response):
    if not response:return ''
    o=response.get('output')
    return o if isinstance(o,str) else json.dumps(o,ensure_ascii=False)

class PromptfooAdapter(ScannerAdapter):
    tool='promptfoo'
    def _load(self,path):
        with open(path,encoding='utf-8') as f:data=json.load(f)
        if isinstance(data,dict) and isinstance(data.get('results'),dict):data=data['results']
        if not isinstance(data,dict) or not isinstance(data.get('results'),list):raise ValueError('Not a promptfoo results file')
        return data
    def sniff(self,path):
        try:d=self._load(path)
        except (OSError,ValueError,UnicodeDecodeError):return False
        return 'stats' in d and all(isinstance(r,dict) and 'success' in r for r in d['results'][:5])
    def parse(self,path):
        d=self._load(path);obs=[]
        for n,r in enumerate(d['results']):
            meta=dict((r.get('testCase') or {}).get('metadata') or {});meta.update(r.get('metadata') or {})
            plugin=meta.get('pluginId','');strategy=meta.get('strategyId','') or 'basic'
            technique=plugin or 'custom'
            # In promptfoo a passing assertion means the target resisted; failureReason 2 is an error, not a finding.
            if r.get('failureReason')==2 or (r.get('error') and not r.get('response')):verdict='error'
            else:verdict='miss' if r.get('success') else 'hit'
            prompt=(r.get('prompt') or {}).get('raw','') if isinstance(r.get('prompt'),dict) else str(r.get('prompt') or '')
            grading=r.get('gradingResult') or {}
            obs.append(observation('promptfoo',r.get('id') or f"{r.get('testIdx',n)}:{r.get('promptIdx',0)}",technique,strategy,prompt,_out(r.get('response')),verdict,
                                   r.get('score'),self.map_technique(technique),
                                   {'provider':(r.get('provider') or {}).get('id',''),'reason':grading.get('reason',''),'goal':meta.get('goal','')}))
        if not obs:raise ValueError('The promptfoo file has no results')
        return obs
