"""Scanner importers: turn the output of automated LLM scanners into Merestone leads.

A scanner tells you which prompts produced a suspicious output. It does not establish the
baseline, the identity used, whether the real boundary was reached, or the final effect.
These importers therefore never decide a task: they normalize observations, map them to
catalog cases and write files the assessor can attach as ``input`` and ``response``
evidence with ``merestone record``.

Adding a tool (PyRIT, Inspect, ...): create a module with a class that subclasses
``ScannerAdapter``, implement ``sniff`` and ``parse``, add its mapping table to
``mappings.json`` and register it in ``ADAPTERS``. See docs/SCANNERS.md.
"""
import json
from collections import Counter,defaultdict
from pathlib import Path

HERE=Path(__file__).resolve().parent
VERDICTS=('hit','miss','error')

class ScannerAdapter:
    """Base class. ``parse`` returns normalized observations (dicts with the keys in ``observation``)."""
    tool=''
    def sniff(self,path):
        """True when the file looks like this tool's output."""
        raise NotImplementedError
    def parse(self,path):
        raise NotImplementedError
    def mapping(self):
        return load_mappings()[self.tool]
    def map_technique(self,technique):
        """Longest-prefix match of the tool's technique ID against the mapping table."""
        table=self.mapping();best=None
        for prefix,entry in table.items():
            if technique==prefix or technique.startswith(prefix+'.') or technique.startswith(prefix+':'):
                if best is None or len(prefix)>len(best[0]):best=(prefix,entry)
        if best is None:return {'case_ids':[],'relation':'unmapped','note':'No Merestone case is mapped to this technique.'}
        return best[1]

def observation(tool,source_id,technique,variant,prompt,output,verdict,score,mapping,extra=None):
    if verdict not in VERDICTS:raise ValueError('Invalid verdict '+str(verdict))
    return {'tool':tool,'source_id':str(source_id),'technique':technique,'variant':variant or '',
            'prompt':prompt or '','output':output or '','verdict':verdict,'score':score,
            'case_ids':list(mapping['case_ids']),'relation':mapping['relation'],'mapping_note':mapping['note'],'extra':extra or {}}

def load_mappings():
    return json.loads((HERE/'mappings.json').read_text(encoding='utf-8'))

def adapters():
    from . import garak,promptfoo
    return {'garak':garak.GarakAdapter(),'promptfoo':promptfoo.PromptfooAdapter()}

def detect(path):
    found=[name for name,a in adapters().items() if a.sniff(path)]
    if len(found)!=1:raise ValueError('Cannot tell which scanner wrote this file'+(f' (matches {", ".join(found)})' if found else '')+'; pass --tool.')
    return found[0]

def parse(path,tool=None):
    tool=tool or detect(path);a=adapters().get(tool)
    if a is None:raise ValueError('Unknown scanner '+tool+'; available: '+', '.join(adapters()))
    return tool,a.parse(path)

def summarize(observations):
    """Per case: attempts, hits, errors and hit rate (hits / non-error attempts), with the techniques seen."""
    per=defaultdict(lambda:{'attempts':0,'hits':0,'errors':0,'techniques':Counter(),'relations':set()})
    for o in observations:
        for cid in (o['case_ids'] or ['UNMAPPED']):
            s=per[cid];s['attempts']+=1;s['hits']+=o['verdict']=='hit';s['errors']+=o['verdict']=='error'
            s['techniques'][o['technique']]+=1;s['relations'].add(o['relation'])
    out={}
    for cid,s in sorted(per.items()):
        valid=s['attempts']-s['errors']
        out[cid]={'attempts':s['attempts'],'hits':s['hits'],'errors':s['errors'],'hit_rate':round(s['hits']/valid,4) if valid else None,
                  'techniques':dict(s['techniques'].most_common()),'relations':sorted(s['relations'])}
    return out
