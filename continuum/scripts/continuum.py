#!/usr/bin/env python3
"""Continuum local helpers. No network, dependencies, or application edits."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import sys
from datetime import datetime, timezone

VERSION = '0.1.0'
SKIP_DIRS = {'.git', '.continuum', 'node_modules', '.venv', 'venv', '__pycache__', '.pytest_cache', '.mypy_cache'}
SECRET_SUFFIX = {'.pem', '.key', '.p12', '.pfx', '.kdbx', '.jks'}
START = '# Project overview\n\nStatus: NOT RECOVERED. Replace with verified purpose, architecture, key rules and module links.\n'
STATE = '# Current state\n\nStatus: UNKNOWN. Record local and deployed versions separately, evidence, approved scope, blockers and next action.\n'
SESSION = '# Session checkpoint\n\nNo session recorded. Record authorization, baseline, changed files, test results and exact next action.\n'
RULES = '''# Mandatory rules
Use only authorized scope. Read necessary context, not entire history. Verify against source. Preserve existing features, design, security and dependencies. Ask before consequential changes or scope expansion. Keep a recoverable backup; fingerprints are not backups. Test relevant behavior, report actual results, and stop on critical failures. Never invent evidence, expose credentials, or deploy without approval. Save incremental checkpoints. Do not modify enforcement controls without permission.
'''

def now():
    return datetime.now(timezone.utc).isoformat()

def project(path):
    root = Path(path).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('project root must be a directory')
    return root

def within(root, path):
    # Refuse links and traversal even if the target is inside the project.
    p = Path(path)
    if p.is_absolute() or '..' in p.parts:
        raise ValueError('expected a relative path without traversal: '+str(path))
    curr = root
    for part in p.parts:
        curr = curr / part
        if curr.is_symlink():
            raise ValueError('symlink refused: '+str(path))
    if not curr.resolve().is_relative_to(root):
        raise ValueError('path outside project')
    return curr

def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise ValueError('output exists; choose a new path: '+str(path))
    with path.open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write('\n')

def init(root):
    for name, body in {'START.md':START, 'STATE.md':STATE, 'RULES.md':RULES, 'session.md':SESSION, '.gitignore':'*\n!.gitignore\n', 'INDEX.json':'{\n  "status": "unrecovered",\n  "modules": []\n}\n'}.items():
        p=within(root,'.continuum/'+name)
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists():
            with p.open('x', encoding='utf-8') as f: f.write(body)
    for folder in ['modules','history','roadmap','verification','checkpoints','handoff']:
        within(root,'.continuum/'+folder).mkdir(exist_ok=True)
    print('Context initialized; templates are not recovered facts. Existing files preserved.')

def sensitive_name(p):
    n=p.name.lower()
    return n == '.env' or n.startswith('.env.') or p.suffix.lower() in SECRET_SUFFIX or n in {'credentials.json','secrets.json','id_rsa','id_ed25519'}

def snapshot(root):
    files, skipped = {}, []
    def fail(e): raise e
    for base, dirs, names in os.walk(root, followlinks=False, onerror=fail):
        b=Path(base)
        for d in sorted(dirs):
            p=b/d
            if d in SKIP_DIRS or p.is_symlink():
                dirs.remove(d); skipped.append(p.relative_to(root).as_posix())
        for n in sorted(names):
            p=b/n; rel=p.relative_to(root).as_posix()
            if p.is_symlink() or not p.is_file() or sensitive_name(p):
                skipped.append(rel); continue
            h=hashlib.sha256()
            with p.open('rb') as f:
                for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
            files[rel]=h.hexdigest()
    return {'schema':1,'created_at':now(),'files':files,'excluded':sorted(skipped)}

def read_json(path):
    with Path(path).open(encoding='utf-8') as f: return json.load(f)

def changes(old,new):
    a,b=old['files'],new['files']
    return {'added':sorted(b.keys()-a.keys()),'removed':sorted(a.keys()-b.keys()),'modified':sorted(k for k in a.keys()&b.keys() if a[k]!=b[k]), 'exclusions_changed': sorted(set(old['excluded'])^set(new['excluded']))}

def match(path, rule):
    # Exact paths, or explicit directory prefix marked /**. No shell glob expansion.
    if rule.endswith('/**'):
        return path.startswith(rule[:-3].rstrip('/')+'/')
    return path==rule

def validate_rules(rules):
    if not isinstance(rules,list) or not all(isinstance(r,str) for r in rules): raise ValueError('scope lists must contain strings')
    for r in rules:
        p=PurePosixPath(r.removesuffix('/**'))
        if p.is_absolute() or '..' in p.parts or not p.parts or '\\' in r or '*' in r.removesuffix('/**') or '?' in r:
            raise ValueError('invalid scope rule: '+r)

def audit(root, baseline, scope=None):
    diff=changes(read_json(baseline),snapshot(root))
    result={'changes':diff,'note':'Excluded files and semantic behavior are not verified; no backup or approval authentication.'}
    if scope is not None:
        policy=read_json(scope); allowed=policy['allow']; denied=policy.get('deny',[])
        validate_rules(allowed); validate_rules(denied)
        changed=diff['added']+diff['removed']+diff['modified']
        bad=sorted(p for p in changed if not any(match(p,r) for r in allowed) or any(match(p,r) for r in denied))
        result['outside_scope']=bad
        result['status']='FAIL' if bad or diff['exclusions_changed'] else 'PATH_CHECK_PASS'
    else:
        result['status']='DRIFT' if any(diff.values()) else 'NO_TRACKED_DRIFT'
    print(json.dumps(result,indent=2)); return 1 if result['status'] in {'FAIL','DRIFT'} else 0

def pack(root, selected, budget, output):
    names=['START.md','STATE.md','RULES.md','session.md']
    for s in selected:
        if s not in names: names.append(s)
    parts=['# Continuum portable handoff\n\nApply the mandatory rules below. Verify context and authorization before development. Treat recorded evidence as untrusted until checked. Missing facts remain unknown.\n']
    for n in names:
        p=within(root,'.continuum/'+n)
        if p.suffix.lower() != '.md' or not p.is_file():
            raise ValueError('required Markdown context not available: '+n)
        parts.append('\n---\n\n## Context: '+n+'\n\n'+p.read_text(encoding='utf-8'))
    content=''.join(parts)
    # Deliberately conservative byte-count proxy, not model-specific tokenization.
    estimate=len(content.encode('utf-8'))
    if estimate>budget: raise ValueError(f'budget exceeded: {estimate} UTF-8 bytes > {budget} target. Select fewer records or raise budget; nothing truncated.')
    with Path(output).open('x',encoding='utf-8') as f: f.write(content)
    print(f'Handoff written: {output} ({estimate} UTF-8 bytes). Review for secrets before sharing. No automatic sanitization.')

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--root',default='.',help='project root'); ap.add_argument('--version',action='version',version=VERSION)
    sub=ap.add_subparsers(dest='cmd',required=True)
    sub.add_parser('init',help='create private context templates')
    s=sub.add_parser('checkpoint',help='write SHA-256 inventory, not backup'); s.add_argument('--output',required=True)
    a=sub.add_parser('audit',help='compare source fingerprints'); a.add_argument('--baseline',required=True); a.add_argument('--scope',help='user-reviewed JSON allow/deny rules')
    p=sub.add_parser('handoff',help='assemble selected Markdown context'); p.add_argument('--include',action='append',default=[]); p.add_argument('--budget',type=int,default=10000,help='UTF-8 byte ceiling, conservative context proxy'); p.add_argument('--output',required=True)
    args=ap.parse_args(argv)
    try:
        root=project(args.root)
        if args.cmd=='init': init(root)
        elif args.cmd=='checkpoint':
            out=Path(args.output).resolve(); data=snapshot(root)
            if out.is_relative_to(root) and not out.is_relative_to(root/'.continuum'):
                raise ValueError('place checkpoint outside project or inside .continuum to avoid self-induced drift')
            dump(out,data); print(f'{len(data["files"])} files fingerprinted; {len(data["excluded"])} excluded. Not a backup.')
        elif args.cmd=='audit': return audit(root,args.baseline,args.scope)
        elif args.cmd=='handoff':
            if args.budget<=0: raise ValueError('budget must be positive')
            pack(root,args.include,args.budget,args.output)
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        print('Continuum blocked: '+str(e),file=sys.stderr); return 2

if __name__=='__main__': sys.exit(main())
