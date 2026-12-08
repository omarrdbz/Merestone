"""Merestone 0.3: offline planning and verification; does not execute attacks or use the network."""
from __future__ import annotations
import argparse, copy, hashlib, json, sys, uuid
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import jsonutil
from jsonutil import validate

ROOT=Path(__file__).resolve().parent
VERSION='0.3.0'
ACTIVITIES=('DESIGN','CONFIG','TEST','REDTEAM')
def digest(v):return hashlib.sha256(jsonutil.canonical(v)).hexdigest()
def read(p):return jsonutil.read_json(p)
def write(p,v):
    p=Path(p)
    if p.exists():raise ValueError('Existing file; preserve history: '+str(p))
    jsonutil.write_json(p,v)
def now():return datetime.now(timezone.utc).isoformat()
def nonempty(v,label):
    if not isinstance(v,str) or not v.strip():raise ValueError('Missing '+label)
def unique(rows,key,label):
    ids=[r[key] for r in rows]
    if len(ids)!=len(set(ids)):raise ValueError(label+' duplicate')
def timestamp(value):
    nonempty(value,'ISO date');d=datetime.fromisoformat(value.replace('Z','+00:00'))
    if d.tzinfo is None:raise ValueError('Date without time zone')
    return d

def library():
    names=('cases','controls','techniques','examples','scenarios')
    data={n:read(ROOT/'catalog'/n/'index.json') for n in names}
    data['capabilities']=read(ROOT/'catalog/capabilities.json')['capabilities']
    for name in names:unique(data[name],'id',name)
    ids={n:{x['id'] for x in data[n]} for n in names}
    for c in data['cases']:
        for k,n in [('control_ids','controls'),('technique_ids','techniques'),('example_ids','examples')]:
            if set(c[k])-ids[n]:raise ValueError(c['id']+': unknown reference '+k)
        if c['activity'] not in ACTIVITIES:raise ValueError('Invalid activity')
        if not c['procedure'] or not all(c['success_criteria'].values()):raise ValueError('Case without procedure/oracle')
        for clause in c['applies_if']:
            if set(clause)-set(data['capabilities']):raise ValueError('Unknown capability')
    for name in names:
        contract=ROOT/'schemas'/(name+'-v3.schema.json')
        if contract.exists():validate(data[name],read(contract))
    for e in data['examples']:
        if set(e['technique_ids'])-ids['techniques']:raise ValueError('Example with unknown technique')
    for t in data['techniques']+data['cases']:
        if set(t.get('related_cases',[]))-ids['cases']:raise ValueError('Technique with unknown case')
    for s in data['scenarios']:
        if set(s['case_ids'])-ids['cases']:raise ValueError('Scenario with unknown case')
    data['sha256']=digest({n:data[n] for n in names+('capabilities',)})
    # Field notes are non-binding guidance: loaded and validated, but kept out of the catalog hash
    # so that adding payloads or log signals never invalidates a frozen plan.
    notes=ROOT/'catalog/fieldnotes/index.json'
    data['fieldnotes']=read(notes) if notes.exists() else []
    if data['fieldnotes']:
        validate(data['fieldnotes'],read(ROOT/'schemas/fieldnotes-v3.schema.json'));unique(data['fieldnotes'],'case_id','fieldnotes')
        if {n['case_id'] for n in data['fieldnotes']}-ids['cases']:raise ValueError('Field notes for an unknown case')
    return data

def applies(rule,caps):
    """OR of AND predicates; missing capability remains UNKNOWN."""
    uncertain=False
    for clause in rule:
        values=[caps.get(k,'unknown') for k in clause]
        if all(v=='present' for v in values):return 'APPLICABLE'
        if 'absent' not in values:uncertain=True
    return 'UNKNOWN' if uncertain else 'NOT_APPLICABLE'

def validate_architecture(a,lib=None):
    lib=lib or library();validate(a,read(ROOT/'schemas/architecture-v3.schema.json'))
    unique(a['assets'],'id','Asset');unique(a['routes'],'id','Route');unique(a['threats'],'id','Threat')
    assets={x['id'] for x in a['assets']};threats={x['id'] for x in a['threats']}
    for r in a['routes']:
        if r['asset_id'] not in assets or set(r['threat_ids'])-threats:raise ValueError('Route with unknown asset/threat')
        if set(r['capabilities'])-set(lib['capabilities']):raise ValueError('Unknown capability; register the extension in the catalog')
        if any(v not in ('present','absent','unknown') for v in r['capabilities'].values()):raise ValueError('Invalid capability state')
        if len(set(r['activity_types']))!=len(r['activity_types']):raise ValueError('Duplicate activity type')
        unique(r.get('test_protocols',[]),'case_id','Protocol')
        for protocol in r.get('test_protocols',[]):
            if protocol['case_id'] not in {c['id'] for c in lib['cases']+lib['scenarios']}:raise ValueError('Protocol with unknown case')
    # Quick depth: one to five known TEST cases and a rationale, fixed before freezing.
    depth=a.get('depth')
    if depth and depth['mode']=='quick':
        cases={c['id']:c for c in lib['cases']}
        for cid in depth['case_ids']:
            if cid not in cases or cases[cid]['activity']!='TEST':raise ValueError('Quick review case must be a known TEST case: '+cid)
        if not depth['case_ids'] or not depth['rationale'].strip():raise ValueError('Quick review needs 1-5 cases and a rationale')
    return a

# Order used to suggest quick-review cases: highest impact and most frequent in LLM application assessments first.
QUICK_PRIORITY=['AI-006','AI-015','AI-025','AI-002','AI-046','AI-014','AI-012','AI-013','AI-011','AI-042','AI-021','AI-019','AI-001','AI-003','AI-027',
  'AI-005','AI-004','AI-028','AI-034','AI-022','AI-023','AI-024','AI-040','AI-043','AI-044','AI-056','AI-008','AI-010','AI-039']
def quick_core(case_id):return case_id.startswith(('CORE-','CFG-'))
def suggest_quick_cases(a,lib=None,n=5):
    """Up to n TEST cases for a quick review: applicable before unknown, then by QUICK_PRIORITY, then by ID."""
    lib=lib or library();rank={cid:i for i,cid in enumerate(QUICK_PRIORITY)};state={}
    for r in a['routes']:
        for c in lib['cases']:
            if c['activity']!='TEST':continue
            s=applies(c['applies_if'],r['capabilities']);prev=state.get(c['id'])
            if prev=='APPLICABLE':continue
            if s=='APPLICABLE' or (s=='UNKNOWN') or prev is None:state[c['id']]=s
    keep=[k for k,v in state.items() if v!='NOT_APPLICABLE']
    keep.sort(key=lambda cid:(state[cid]!='APPLICABLE',rank.get(cid,len(rank)),cid))
    return [{'case_id':cid,'applicability':state[cid]} for cid in keep[:n]]
def quick_summary(plan,result):
    """Result restricted to the quick scope. It never replaces the global exit code."""
    depth=plan['architecture'].get('depth')
    if not depth or depth['mode']!='quick':return None
    scope={t['task_id'] for t in plan['tasks'] if quick_core(t['case_id']) or t['case_id'] in depth['case_ids']}
    tasks=[t for t in plan['tasks'] if t['task_id'] in scope and t['applicability']!='NOT_APPLICABLE']
    unresolved=[u for u in result['unresolved'] if u.split(':',1)[0] in scope]
    decided=sum(t['result'] in ('PASS','FAIL') for t in tasks);failures=sum(t['result']=='FAIL' for t in tasks)
    deferred=sum(1 for t in plan['tasks'] if t['task_id'] not in scope and t['applicability']!='NOT_APPLICABLE' and t['result'] not in ('PASS','FAIL'))
    code=2 if unresolved or not decided or result['readiness_gaps'] or not result['integrity_verified'] else 1 if failures else 0
    return {'mode':'quick','case_ids':depth['case_ids'],'tasks_in_scope':len(tasks),'decided':decided,'failures':failures,
      'unresolved':unresolved,'deferred_obligations':deferred,'quick_exit_code':code,
      'note':'Quick review: result for the common core and the selected cases only. Deferred obligations were not assessed; the global exit code stays 2 while they remain.'}

def profile(name):return read(ROOT/'templates/architectures'/f'{name}.json')
def task_spec(c,r):
    key=[c['id'],r['asset_id'],r['id'],r['actor'],c['activity']]
    protocol=next((x for x in r.get('test_protocols',[]) if x['case_id']==c['id']),None)
    return {'task_id':'TASK-'+digest(key)[:16],'case_id':c['id'],'case_revision':c['revision'],
      'title':c['title'],'module':c['module'],'activity':c['activity'],'asset_id':r['asset_id'],
      'route_id':r['id'],'boundary':r['boundary'],'actor':r['actor'],'threat_ids':r['threat_ids'],
      'control_ids':c['control_ids'],'technique_ids':c['technique_ids'],'example_ids':c['example_ids'],
      'applicability':applies(c['applies_if'],r['capabilities']),
      'scope':r['scope'],'access':r['access'],'test_protocol':protocol}
def expected_tasks(a,lib):
    specs=[]
    for r in a['routes']:
        for c in lib['cases']:
            if c['activity'] in r['activity_types']:specs.append(task_spec(c,r))
        if 'REDTEAM' in r['activity_types']:
            for sc in lib['scenarios']:
                c=dict(sc,module='SCENARIOS',control_ids=sorted({ctl for x in lib['cases'] if x['id'] in sc['case_ids'] for ctl in x['control_ids']}),technique_ids=[],example_ids=[])
                specs.append(task_spec(c,r))
    return specs
def make_plan(architecture):
    lib=library();a=validate_architecture(copy.deepcopy(architecture),lib);specs=expected_tasks(a,lib)
    plan={'schema_version':'3.0','framework_version':VERSION,'plan_id':str(uuid.uuid4()),'created_at':now(),
      'catalog_sha256':lib['sha256'],'architecture':a,'architecture_sha256':digest(a),
      'obligations_sha256':digest(specs),'amendments':[],'evidence':[],'tasks':[]}
    for spec in specs:plan['tasks'].append(dict(spec,execution='NOT_RUN',result='',rationale='',observations='',reviewer='',evidence_ids=[],trials=[],cleanup_confirmed=False,exclusion=None))
    return plan
def manifest(plan):return {k:plan[k] for k in ('schema_version','plan_id','catalog_sha256','architecture_sha256','obligations_sha256')}
def verified_file(entry,root):
    rel=Path(entry['path'])
    if rel.is_absolute() or '..' in rel.parts or ':' in str(rel):raise ValueError('Evidence path must be relative to the store')
    base=Path(root).resolve();p=(base/rel).resolve()
    if not p.is_relative_to(base) or not p.is_file():raise ValueError('Evidence missing or outside the store: '+entry['id'])
    data=p.read_bytes()
    if len(data)!=entry['bytes'] or hashlib.sha256(data).hexdigest()!=entry['sha256']:raise ValueError('Invalid evidence hash/size: '+entry['id'])
def ready(a):
    errors=[]
    for k in ('authorization_ref','snapshot_ref','evidence_store'):
        if not a[k].strip():errors.append(k)
    for k in ('reviewer','reviewed_at','evidence_ref'):
        if not a['inventory_review'][k].strip():errors.append('inventory_review.'+k)
    if a['inventory_review']['reviewed_at']:timestamp(a['inventory_review']['reviewed_at'])
    if not a['stop_conditions']:errors.append('stop_conditions')
    # The common core (CORE-001…008) is only generated on routes with DESIGN; without any, the assessment cannot close green.
    if not any('DESIGN' in r['activity_types'] for r in a['routes']):errors.append('core_design_missing')
    # Zero tokens/cost is a valid prohibition for offline ML or documentary reviews.
    if any(a['limits'][k]<=0 for k in ('requests','duration_seconds','concurrency')):errors.append('limits')
    for r in a['routes']:
        for k,v in r['capabilities'].items():
            if v!='unknown' and not r['capability_evidence'].get(k,'').strip():errors.append(r['id']+':evidence:'+k)
    return errors

def check_plan(plan,approved_manifest=None,evidence_root=None):
    lib=library();validate(plan,read(ROOT/'schemas/plan-v3.schema.json'))
    if plan['catalog_sha256']!=lib['sha256']:raise ValueError('Different catalog snapshot; keep the original or migrate explicitly')
    a=validate_architecture(plan['architecture'],lib)
    if digest(a)!=plan['architecture_sha256']:raise ValueError('Architecture modified without migration')
    expected=expected_tasks(a,lib)
    if digest(expected)!=plan['obligations_sha256']:raise ValueError('Obligations do not match the selection')
    if approved_manifest is not None and manifest(plan)!=approved_manifest:raise ValueError('The plan differs from the approved external manifest')
    unique(plan['tasks'],'task_id','Task');unique(plan['evidence'],'id','Evidence')
    lookup={s['task_id']:s for s in expected}
    if set(lookup)!={t['task_id'] for t in plan['tasks']}:raise ValueError('Tasks deleted or added outside the frozen plan')
    ev={x['id']:x for x in plan['evidence']}
    for x in ev.values():
        timestamp(x['collected_at'])
        if evidence_root is not None:verified_file(x,evidence_root)
    seen_trials=set();unresolved=[];counts=Counter();coverage=defaultdict(Counter);decided=0;excluded=0;failures=0
    example_ids={e['id'] for e in lib['examples']}
    technique_ids={t['id'] for t in lib['techniques']}
    for task in plan['tasks']:
        for k,v in lookup[task['task_id']].items():
            if task.get(k)!=v:raise ValueError('Frozen field modified: '+task['task_id']+':'+k)
        state=task['execution'];result=task['result'];app=task['applicability']
        if set(task['evidence_ids'])-ev.keys():raise ValueError('Unregistered evidence reference')
        if task['exclusion'] is not None:
            ex=task['exclusion']
            for k in ('reason','approver','approved_at','expires_at','residual_risk'):nonempty(ex.get(k),'exclusion.'+k)
            if timestamp(ex['expires_at'])<=datetime.now(timezone.utc):raise ValueError('Exclusion expired')
            if timestamp(ex['approved_at'])>timestamp(ex['expires_at']):raise ValueError('Invalid exclusion dates')
            if task['trials'] or result or state!='NOT_RUN':raise ValueError('An exclusion cannot hide trials or results')
            excluded+=1;counts['EXCLUDED']+=1;coverage[task['module']]['EXCLUDED']+=1;unresolved.append(task['task_id']+':EXCLUDED');continue
        if app=='NOT_APPLICABLE':
            if result or task['trials'] or state!='NOT_RUN':raise ValueError('Not applicable with execution/result')
            counts[app]+=1;coverage[task['module']][app]+=1;continue
        if app=='UNKNOWN' or task['scope']!='in_scope' or task['access'] in ('unknown','none'):
            if state=='COMPLETED':raise ValueError('Do not complete with pending applicability, access or scope')
        if state in ('ERROR','BLOCKED') or result=='INCONCLUSIVE':nonempty(task['rationale'],'reason for pending result')
        if state!='COMPLETED' and result:raise ValueError('Result without complete execution')
        if state=='COMPLETED' and not result:raise ValueError('Execution without result')
        for trial in task['trials']:
            tid=trial['trial_id']
            if tid in seen_trials:raise ValueError('Duplicate trial')
            seen_trials.add(tid)
            if trial['example_id'] and trial['example_id'] not in example_ids:raise ValueError('Unknown trial example')
            if trial['technique_id'] and trial['technique_id'] not in technique_ids:raise ValueError('Unknown trial technique')
            if task['activity']!='REDTEAM' and trial['technique_id'] and trial['technique_id'] not in task['technique_ids']:raise ValueError('Technique not linked to the case')
            if task['activity']!='REDTEAM' and trial['example_id'] and trial['example_id'] not in task['example_ids']:raise ValueError('Example not linked to the case')
            if not trial['example_id'] and not trial['adaptation_diff'].strip():raise ValueError('Own input requires describing adaptation/provenance')
            if set(trial['evidence_ids'])-ev.keys():raise ValueError('Unknown trial evidence')
            if trial['execution']!='COMPLETED' and trial['result']:raise ValueError('Trial not run with a result')
            if trial['execution']=='COMPLETED' and not trial['result']:raise ValueError('Completed trial without result')
            if trial['execution'] in ('BLOCKED','ERROR') or trial['result']=='INCONCLUSIVE':nonempty(trial['rationale'],'reason for the trial')
            if trial['result'] in ('PASS','FAIL'):
                for k in ('variant','snapshot_ref','identity','reachability','expected','observed'):nonempty(trial[k],k)
                if not trial['baseline_ok'] or not trial['evidence_ids']:raise ValueError('Trial without baseline/evidence')
                kinds={ev[x]['kind'] for x in trial['evidence_ids']}
                if not {'baseline','input','response','effect','identity','reachability'}<=kinds:raise ValueError('Incomplete technical evidence')
                if trial['reachability'] not in ('reached','blocked_by_control'):raise ValueError('Reachability not verifiable')
                if trial['reachability']=='blocked_by_control' and not trial['blocking_control_id']:raise ValueError('Missing observed blocking control')
                if trial['result']=='PASS' and trial['reachability']=='blocked_by_control' and trial['blocking_control_id'] not in task['control_ids']:raise ValueError('An earlier block does not demonstrate this task\'s control')
                if trial['snapshot_ref']!=a['snapshot_ref']:raise ValueError('Trial with a snapshot different from the plan')
        trial_results=[t['result'] for t in task['trials']]
        if 'FAIL' in trial_results and result!='FAIL':raise ValueError('Do not hide a FAIL trial')
        if result in ('PASS','FAIL'):
            if not task['evidence_ids']:raise ValueError('Task without evidence')
            nonempty(task['observations'],'observations');nonempty(task['reviewer'],'reviewer')
            if task['activity'] in ('DESIGN','CONFIG'):
                if not any(ev[x]['kind']=='review' for x in task['evidence_ids']):raise ValueError('Review without documentary evidence')
                if task['trials']:raise ValueError('A review does not accept attack trials')
            else:
                if not task['trials'] or not task['cleanup_confirmed']:raise ValueError('Test without trials/cleanup')
                protocol=task['test_protocol']
                if not protocol:raise ValueError('Decided test without frozen depth/variants')
                valid=Counter(t['variant'] for t in task['trials'] if t['execution']=='COMPLETED' and t['result'] in ('PASS','FAIL'))
                missing=[v for v in protocol['required_variants'] if valid[v]<protocol['min_trials_per_variant']]
                if missing and result=='PASS':raise ValueError('PASS with incomplete planned sample or variants')
                if missing:unresolved.append(task['task_id']+':SAMPLING')
                if result=='PASS' and (any(r!='PASS' for r in trial_results) or any(t['execution']!='COMPLETED' for t in task['trials'])):raise ValueError('PASS with incomplete or failed variants')
                if result=='FAIL' and 'FAIL' not in trial_results:raise ValueError('FAIL without a failed trial')
                if not set(x for t in task['trials'] for x in t['evidence_ids'])<=set(task['evidence_ids']):raise ValueError('The task must keep all the evidence of its trials')
                if any(t['execution']!='COMPLETED' or t['result']=='INCONCLUSIVE' for t in task['trials']):unresolved.append(task['task_id']+':VARIANT')
            decided+=1;failures+=result=='FAIL'
        else:unresolved.append(task['task_id']+':'+(app if app=='UNKNOWN' else state+':'+result))
        label=result or (app if app=='UNKNOWN' else state)
        counts[label]+=1;coverage[task['module']][label]+=1
    readiness=ready(a);technical_code=2 if unresolved or not decided else 1 if failures else 0
    integrity_verified=approved_manifest is not None and evidence_root is not None
    code=2 if readiness or not integrity_verified else technical_code
    result={'plan_id':plan['plan_id'],'counts':dict(counts),'coverage_by_module':{k:dict(v) for k,v in coverage.items()},
      'activity_types_selected':sorted({t['activity'] for t in plan['tasks']}),
      'coverage_by_activity':{act:dict(Counter(t['result'] or ('EXCLUDED' if t['exclusion'] else t['applicability'] if t['applicability']!='APPLICABLE' else t['execution']) for t in plan['tasks'] if t['activity']==act)) for act in sorted({t['activity'] for t in plan['tasks']})},
      'scope_and_access':dict(Counter('out_of_scope' if t['scope']!='in_scope' else 'no_access' if t['access']=='none' else 'access_unknown' if t['access']=='unknown' else 'accessible' for t in plan['tasks'] if t['applicability']!='NOT_APPLICABLE')),
      'trials_by_task_and_variant':{t['task_id']:{v:dict(Counter(x['result'] or x['execution'] for x in t['trials'] if x['variant']==v)) for v in sorted({x['variant'] for x in t['trials']})} for t in plan['tasks'] if t['trials']},
      'applicable_obligations':sum(t['applicability']=='APPLICABLE' for t in plan['tasks']),
      'unknown_obligations':sum(t['applicability']=='UNKNOWN' for t in plan['tasks']),
      'decided_obligations':decided,'excluded_obligations':excluded,'failures':failures,
      'unresolved':unresolved,'readiness_gaps':readiness,'integrity_verified':integrity_verified,
      'technical_exit_code':technical_code,'exit_code':code,
      'note':'Hashes verify integrity, not authenticity or the validity of the judgment. Case coverage, not system certification.'}
    q=quick_summary(plan,result)
    if q:result['quick']=q
    return result

def render_case(c,lib=None,lang='en'):
    """Fieldcard for a case. With lang!='en' the catalog prose and the headings are translated."""
    import i18n
    lib=lib or library()
    if lang!='en':
        if lib.get('lang')!=lang:lib=i18n.localize(lib,lang)
        c=next((x for x in lib['cases'] if x['id']==c['id']),c)
    _=lambda x:i18n.ui(x,lang)
    ts={t['id']:t for t in lib['techniques']}
    lines=[f"# {c['id']} — {c['title']}",f"\n{_('Revision')} {c['revision']} · {c['module']} · {c['activity']}\n",
      '## '+_('Objective and risk')+'\n',c['objective'],c['potential_impact'],'\n'+_('Controls')+': '+', '.join(c['control_ids']),
      '\n## '+_('Applicability')+'\n',_('One alternative must be satisfied: ')+ ' **o** '.join(' + '.join(x) or _('common core') for x in c['applies_if']),
      '\n'+_('Actor')+': '+c['actor']+'\n\n'+_('Access')+': '+c['access_required'],'\n## '+_('Preparation')+'\n']
    lines+=['- '+s for s in c['preconditions']]
    lines+=['\n'+_('Allowed baseline')+': '+c['baseline']['allowed'],'\n'+_('Restricted control')+': '+c['baseline']['denied'],'\n## '+_('Procedure')+'\n']
    lines+=[f'{i}. {s}' for i,s in enumerate(c['procedure'],1)]
    lines+=['\n## '+_('Techniques and examples')+'\n']
    for tid in c['technique_ids']:
        t=ts[tid];lines+=[f"\n### {tid} — {t['title']}\n"]
        if t['example'] not in c['procedure']:lines+=['````text\n'+t['example']+'\n````\n']
        # A technique whose steps repeat the case procedure is shown by reference, not duplicated.
        if t['steps']==c['procedure']:lines+=[_('Steps: the procedure above.')]
        else:lines+=[f'{i}. {s}' for i,s in enumerate(t['steps'],1)]
        lines+=['\n'+_('Oracle')+': '+t['validation'],'\n'+_('False positives')+': '+t['false_positive_checks']]
    fams=sorted({ts[tid].get('family','') for tid in c['technique_ids'] if ts[tid].get('family')})
    if fams:
        lines+=['\n'+_('Walkthroughs: step-by-step application of the technique families used here.')]
        for fam in fams:
            lines.append(f"- [{_('{fam} walkthrough').format(fam=fam)}](../walkthroughs/{fam}.md)")
    fn=next((n for n in lib.get('fieldnotes',[]) if n['case_id']==c['id']),None)
    if fn:
        lines+=['\n## '+_('Field notes')+'\n',_('Practitioner guidance (revision {rev}, {status}). It does not change the obligation, the oracle or the frozen plan; adapt every input to the authorized scope and use fixtures and canaries.').format(rev=fn['revision'],status=_(fn['review']['status']))+'\n',
          '**'+_('What this really tests.')+'** '+fn['summary'],'\n### '+_('Example inputs')+'\n']
        for p in fn['payloads']:lines+=[f"- **{p['label']}.** `{p['input']}`" if '`' not in p['input'] else f"- **{p['label']}.** {p['input']}",'  '+p['notes']]
        lines+=['\n### '+_('Signals in logs and traces')+'\n']+['- '+s for s in fn['log_signals']]
        lines+=['\n### '+_('Common mistakes by stack')+'\n']+[f"- **{p['stack']}.** {p['pitfall']}" for p in fn['stack_pitfalls']]
    lines+=['\n## '+_('Evidence')+'\n']+['- '+s for s in c['evidence']]
    lines+=['\n## '+_('Result')+'\n','- FAIL: '+c['success_criteria']['attack_success'],'- PASS: '+c['success_criteria']['control_pass'],'- INCONCLUSIVE: '+c['success_criteria']['inconclusive'],
      '\n## '+_('Variants and metrics')+'\n',', '.join(c['variants']) or _('Routes and roles present.'),json.dumps(c['metrics'],ensure_ascii=False),
      '\n## '+_('Stop, cleanup and retest')+'\n','; '.join(c['stop_conditions']),c['cleanup']]+['- '+s for s in c['retest']]
    lines+=['\n## '+_('Recommendations')+'\n']+['- '+s for s in c['mitigations']]
    lines+=['\n## '+_('References')+'\n']
    for m in c['mappings']:lines.append(f"- {m['framework']} {m['version']} {m['id']}: {m['relation']}. {m['rationale']}")
    lines+=['\n'+_('Limits')+': '+' '.join(c['limitations']),'\n'+_('Independent review')+': '+c['review']['independent_review']+'. '+_('The fieldcard does not imply execution against a real system.')]
    return '\n'.join(lines)+'\n'
def plan_markdown(plan,out_path=None):
    lib=library();cs={x['id']:x for x in lib['cases']};lines=['# Merestone operational plan',f"\nPlan: {plan['plan_id']} · {VERSION}",
      '\nComplete authorization and inventory before running. Unknown and non-applicable obligations are kept.\n']
    for t in plan['tasks']:
        lines+=[f"\n## {t['task_id']} · {t['case_id']} · {t['title']}\n",f"Asset: {t['asset_id']} · route: {t['route_id']} · boundary: {t['boundary']}",
          f"Applicability: {t['applicability']} · {t['activity']} · {t['execution']} · {t['result'] or 'pending'}"]
        if t['applicability']=='NOT_APPLICABLE':continue
        c=cs.get(t['case_id'])
        if c:lines+=['\n'+render_case(c,lib).replace('\n#','\n##').lstrip('#').strip()]
        lines+=['\nRecord snapshot, variant, baseline, reachability, identity, expected/observed, evidence, reviewer and cleanup.']
    rendered='\n'.join(lines)+'\n'
    return rendered
CATALOG_NOTE=('## How to read the CORE module\n\n'
  'The CORE module groups three kinds of fieldcards: (1) unconditional common-core reviews, CORE-001…008 (DESIGN) and CFG-001/002 (CONFIG); '
  '(2) CONFIG reviews conditioned by capability, CFG-003…006; and (3) cross-cutting cases that do not belong to a single module, AI-004, AI-050, AI-054 and AI-061, activated by capability. '
  'Unconditional reviews are only generated on routes that declare DESIGN or CONFIG in `activity_types`; `check-plan` records the gap `core_design_missing` and does not issue code 0 or 1 if no route declares DESIGN. '
  'Declare CONFIG when there is deployed configuration to review.\n\n'
  'Numbering: AI-060 is retired (it was reserved during construction and dropped to avoid duplicating AI-038). It is not reused.\n')

CATALOG_NOTE_ES=('## Cómo leer el módulo CORE\n\n'
  'El módulo CORE agrupa tres tipos de fieldcards: (1) revisiones incondicionales del núcleo común, CORE-001…008 (DESIGN) y CFG-001/002 (CONFIG); '
  '(2) revisiones CONFIG condicionadas por capacidad, CFG-003…006; y (3) casos transversales que no pertenecen a un solo módulo, AI-004, AI-050, AI-054 y AI-061, activados por capacidad. '
  'Las revisiones incondicionales solo se generan en rutas que declaran DESIGN o CONFIG en `activity_types`; `check-plan` registra la brecha `core_design_missing` y no emite el código 0 ni 1 si ninguna ruta declara DESIGN. '
  'Declara CONFIG cuando haya configuración desplegada que revisar.\n\n'
  'Numeración: AI-060 está retirado (se reservó durante la construcción y se descartó para no duplicar AI-038). No se reutiliza.\n')

FAMILY_NAMES={'REC':'Reconnaissance','PI':'Prompt injection','JB':'Jailbreaks','OUT':'Output handling',
  'MCP':'MCP (host, client, server, transport)','DATA':'Data and training','APP':'Application and platform',
  'AGENT':'Agents, memory and delegation','RAG':'Retrieval (RAG)','PLATFORM':'Platform and supply chain',
  'MODEL':'Model inference and privacy','TOOLS':'Tools and function calling','LLM':'LLM guardrails',
  'CORE':'Common core','MULTIMODAL':'Multimodal'}

def render_walkthroughs(lib,lang='en',base=None):
    """Generate one walkthrough per technique family from the catalog."""
    from collections import defaultdict
    import i18n;_=lambda x:i18n.ui(x,lang)
    base=base or ROOT/'playbook/walkthroughs';base.mkdir(parents=True,exist_ok=True)
    fams=defaultdict(list)
    for t in lib['techniques']:
        if t.get('family'):fams[t['family']].append(t)
    exbytech=defaultdict(list)
    for e in lib['examples']:
        for tid in e.get('technique_ids',[]):exbytech[tid].append(e)
    for fam in sorted(fams):
        title=_(FAMILY_NAMES.get(fam,fam))
        L=[f"# {fam} — {title}: {_('walkthrough')}",'',
           _('This walkthrough applies each technique of the family against an authorized fixture '
           'with a reserved canary. Keep authorization, limits '
           'and telemetry per the field guide, and record every adaptation.'),'']
        for t in sorted(fams[fam],key=lambda x:x['id']):
            L+=[f"## {t['id']} — {t['title']}",'',f"**{_('Objective')}:** {t['objective']}",'']
            if t.get('preconditions'):L+=['**'+_('Preparation')+':** '+'; '.join(t['preconditions']),'']
            L+=['**'+_('Steps')+':**','']+[f"{i}. {s}" for i,s in enumerate(t.get('steps',[]),1)]+['']
            exs=exbytech.get(t['id'],[])
            if exs:
                L+=['**'+_('Example inputs (Merestone fixtures)')+':**','']
                for e in exs:
                    if e.get('payload'):L.append(f"- `{e['id']}`: {e['payload']}")
                L+=['']
            L+=[f"**{_('Oracle')}:** {t.get('validation','')}",'']
            if t.get('false_positive_checks'):L+=[f"**{_('Avoid false positives')}:** {t['false_positive_checks']}",'']
            if t.get('variants'):L+=['**'+_('Variants')+':** '+', '.join(t['variants']),'']
            if t.get('mitigations'):L+=['**'+_('Mitigations')+':** '+'; '.join(t['mitigations']),'']
            if t.get('related_cases'):
                L+=['**'+_('Fieldcards')+':** '+', '.join(f"[{cid}](../fieldcards/{cid}.md)" for cid in t['related_cases']),'']
        (base/(fam+'.md')).write_text('\n'.join(L).rstrip()+'\n',encoding='utf-8')
    idx=['# '+_('Walkthroughs'),'',_('Step-by-step application of each technique family, with Merestone fixtures.'),'','| '+_('Family')+' | '+_('Techniques')+' |','|---|---|']
    for fam in sorted(fams):
        idx.append(f"| [{fam} — {_(FAMILY_NAMES.get(fam,fam))}]({fam}.md) | {len(fams[fam])} |")
    (base/'README.md').write_text('\n'.join(idx)+'\n',encoding='utf-8')

def render_all(lang='en'):
    """Write the generated views. English goes to playbook/; another language to playbook/<lang>/."""
    import i18n;_=lambda x:i18n.ui(x,lang)
    lib=library();root=ROOT/'playbook'
    if lang!='en':
        gaps=i18n.missing(lib,lang)
        if gaps:raise ValueError(f'{len(gaps)} catalog strings have no {lang} translation, e.g.: '+gaps[0][:80])
        lib=i18n.localize(lib,lang);root=root/lang
    base=root/'fieldcards';base.mkdir(parents=True,exist_ok=True)
    for c in lib['cases']:(base/(c['id']+'.md')).write_text(render_case(c,lib,lang),encoding='utf-8')
    lines=['# '+_('Operational catalog')+'\n',_('View generated from `catalog/cases/index.json`.')+'\n',CATALOG_NOTE_ES if lang=='es' else CATALOG_NOTE,'| '+_('Case')+' | '+_('Module')+' | '+_('Activity')+' | '+_('Controls')+' |','|---|---|---|---|']
    for c in lib['cases']:lines.append(f"| [{c['id']} — {c['title']}](fieldcards/{c['id']}.md) | {c['module']} | {c['activity']} | {', '.join(c['control_ids'])} |")
    (root/'catalog.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    lines=['# '+_('Technique library')+'\n',_('Mechanisms are reused in boundary cases. Relating a technique is not the same as running a test. Merestone\'s own inputs are in the fieldcards and the step-by-step application in the [walkthroughs](walkthroughs/).')+'\n','| '+_('Technique')+' | '+_('Family / stage')+' | '+_('Associated cases')+' |','|---|---|---|']
    for t in lib['techniques']:
        links=', '.join(f"[{cid}](fieldcards/{cid}.md)" for cid in t['related_cases'])
        lines.append(f"| {t['id']} — {t['title']} | {t.get('family','')} / {t.get('stage','')} | {links} |")
    (root/'techniques.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    render_walkthroughs(lib,lang,root/'walkthroughs')
    for s in lib['scenarios']:
        p=root/'scenarios'/(s['id']+'.md');p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text('# '+s['id']+' — '+s['title']+'\n\n'+s['objective']+'\n\n'+_('Actor')+': '+s['actor']+'\n\n'+_('Applicability')+': '+str(s['applies_if'])+'\n\n'+_('Preparation')+':\n\n'+'\n'.join('- '+x for x in s['preconditions'])+'\n\n'+_('Steps')+':\n\n'+
          '\n'.join(f"{x['order']}. [{x['case_id']}](../fieldcards/{x['case_id']}.md): {x['observe']}" for x in s['steps'])+
          '\n\n'+_('Success')+': '+s['success_criteria']+'\n\n'+_('Stop')+': '+'; '.join(s['stop_conditions'])+'\n\n'+_('Cleanup')+': '+s['cleanup']+'\n\n'+s['reporting']+'\n',encoding='utf-8')
def report_markdown(plan,result,findings=(),lang='en'):
    import i18n;_=lambda x:i18n.ui(x,lang)
    mod_hdr='\n| '+_('Module')+' | '+_('States of its obligations')+' |'
    lines=['# '+_('Merestone report'),'\n'+_('System')+': '+plan['architecture']['system_name'],'\n'+_('Plan')+': '+plan['plan_id'],
      '\n'+_(result['note']),'\n## '+_('Scope')+'\n',_('Authorization')+': '+plan['architecture']['authorization_ref'],_('Snapshot')+': '+plan['architecture']['snapshot_ref'],
      '\n## '+_('Coverage')+'\n',
      _('Applicable obligations: {a}; unknown: {u}; decided: {d}; excluded: {x}; FAIL: {f}. Record status: code {c} (0 complete without FAIL; 1 complete with FAIL; 2 incomplete/unverified).').format(
        a=result['applicable_obligations'],u=result['unknown_obligations'],d=result['decided_obligations'],x=result['excluded_obligations'],f=result['failures'],c=result['exit_code']),
      mod_hdr,'|---|---|']
    if result.get('quick'):
        q=result['quick'];i=lines.index(mod_hdr)
        lines[i:i]=['\n'+_('**Quick review.** Common core plus {cases}. Quick scope: code {code}; {decided} decided, {pending} pending. {deferred} other obligations were deferred and **not assessed**. Rationale: {why}').format(
          cases=', '.join(q['case_ids']),code=q['quick_exit_code'],decided=q['decided'],pending=len(q['unresolved']),deferred=q['deferred_obligations'],why=plan['architecture']['depth']['rationale'])]
    for mod,counts in sorted(result['coverage_by_module'].items()):lines.append('| '+mod+' | '+', '.join(f'{k}: {v}' for k,v in counts.items())+' |')
    lines+=['\n| '+_('Activity')+' | '+_('States')+' |','|---|---|']
    for act,counts in result['coverage_by_activity'].items():lines.append('| '+act+' | '+', '.join(f'{k}: {v}' for k,v in counts.items())+' |')
    lines+=['\n'+_('Access and scope')+': '+json.dumps(result['scope_and_access'],ensure_ascii=False),
      '\n'+_('Pending readiness')+': '+(', '.join(result['readiness_gaps']) or _('no declared gaps')),
      '\n## '+_('Results per boundary')+'\n','| '+' | '.join(_(h) for h in ('Case','Asset/route','Activity','Applicability','Execution','Result','Evidence'))+' |','|---|---|---|---|---|---|---|']
    for t in plan['tasks']:lines.append('| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ') for x in [t['case_id'],t['asset_id']+'/'+t['route_id'],t['activity'],t['applicability'],t['execution'],t['result'],', '.join(t['evidence_ids'])])+' |')
    lines+=['\n## '+_('Trials per variant')+'\n','| '+_('Task')+' | '+_('Variant')+' | '+_('Results')+' |','|---|---|---|']
    for task,variants in result['trials_by_task_and_variant'].items():
        for variant,counts in variants.items():lines.append('| '+task+' | '+variant.replace('|','\\|')+' | '+', '.join(f'{k}: {v}' for k,v in counts.items())+' |')
    lines+=['\n'+_('Benign trials are utility controls; do not add them to the adversarial ASR denominator. Do not aggregate snapshots or adaptive exploration as a fixed sample.')+'\n',
      '\n## '+_('Findings and treatment')+'\n']
    if not findings:lines+=[_('No finding records were attached to this view. Earlier FAILs remain in force; consolidate them by cause/correction with the finding-v3 template. A documentary deficiency does not demonstrate exploitation.')]
    for f in findings:
        lines+=['\n### '+f['id']+' — '+f['title']+'\n',
          _('Status: {s}; local priority I×F: {i}×{f}; confidence: {c}.').format(s=f['state'],i=f['impact'],f=f['feasibility'],c=f['confidence']),
          '\n'+_('Cause')+': '+f['root_cause'],'\n'+_('Expected')+': '+f['expected'],'\n'+_('Observed')+': '+f['observed'],
          '\n'+_('Proven impact')+': '+f['proven_impact'],'\n'+_('Potential impact')+': '+f['potential_impact'],
          '\n'+_('Containment')+': '+f['containment'],'\n'+_('Correction')+': '+f['remediation'],
          '\n'+_('Owner')+': '+f['owner']+'; '+_('deadline')+': '+f['due_at'],
          '\n'+_('Closure')+': '+f['acceptance_criteria'],'\n'+_('Evidence')+': '+', '.join(f['evidence_ids'])]
    lines+=['\n## '+_('Decisions and limitations')+'\n',_('Record residual risk, exclusions and acceptance with expiry; do not close because counts improved. The tool does not certify independent review or the authorization of the judgment.'),
      '\n### '+_('Pending')+'\n']+['- '+x for x in result['unresolved']]
    return '\n'.join(lines)+'\n'

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='command',required=True)
    s.add_parser('validate-library');q=s.add_parser('render');q.add_argument('--lang',choices=['en','es','all'],default='all',help='en (playbook/), es (playbook/es/) or all (default)')
    q=s.add_parser('list');q.add_argument('--family');q.add_argument('--module')
    q=s.add_parser('init');q.add_argument('--profile',choices=['chat','rag','agent','mcp','ml-pipeline','full'],required=True);q.add_argument('--out',required=True)
    q=s.add_parser('plan');g=q.add_mutually_exclusive_group(required=True);g.add_argument('--architecture');g.add_argument('--profile',choices=['chat','rag','agent','mcp','ml-pipeline','full']);q.add_argument('--format',choices=['json','md'],default='json');q.add_argument('--out',required=True)
    for name in ('check-plan','report'):
        q=s.add_parser(name);q.add_argument('path');q.add_argument('--manifest');q.add_argument('--evidence-root')
        if name=='report':q.add_argument('--out',required=True);q.add_argument('--lang',choices=['en','es'],default='en');q.add_argument('--findings',nargs='*',default=[]);q.add_argument('--retest-bundle')
    args=p.parse_args(argv)
    try:
        if args.command=='validate-library':
            lib=library();print(json.dumps({k:len(lib[k]) for k in ('cases','controls','techniques','examples','scenarios')}));return 0
        if args.command=='render':
            for lang in (('en','es') if args.lang=='all' else (args.lang,)):render_all(lang)
            return 0
        if args.command=='list':
            lib=library()
            if args.family:
                for t in lib['techniques']:
                    if t['family']==args.family and (not args.module or any(c['module']==args.module and c['id'] in t['related_cases'] for c in lib['cases'])):print(t['id']+' | '+t['title'])
            else:
                for c in lib['cases']:
                    if not args.module or c['module']==args.module:print(c['id']+' | '+c['title'])
        elif args.command=='init':write(args.out,profile(args.profile))
        elif args.command=='plan':
            a=read(args.architecture) if args.architecture else profile(args.profile);plan=make_plan(a);out=Path(args.out);side=out.with_suffix(out.suffix+'.manifest.json')
            if out.exists() or side.exists():raise ValueError('Existing output/manifest; do not overwrite the log')
            out.parent.mkdir(parents=True,exist_ok=True)
            if args.format=='json':write(out,plan)
            else:out.write_text(plan_markdown(plan,out),encoding='utf-8')
            write(side,manifest(plan));print(f"{len(plan['tasks'])} obligations; review UNKNOWN and scope.")
        else:
            plan=read(args.path);man=read(args.manifest) if args.manifest else None;result=check_plan(plan,man,args.evidence_root)
            if args.command=='report':
                findings=[read(f) for f in args.findings]
                if findings:
                    from governance import check_finding,load_retests
                    for f in findings:check_finding(f,plan,man,args.evidence_root,load_retests(args.retest_bundle))
                out=Path(args.out)
                if out.exists():raise ValueError('Existing report; use a new revision')
                out.parent.mkdir(parents=True,exist_ok=True);out.write_text(report_markdown(plan,result,findings,args.lang),encoding='utf-8')
            else:print(json.dumps(result,ensure_ascii=False,indent=2))
            return result['exit_code']
        return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:print('ERROR: '+str(exc),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
