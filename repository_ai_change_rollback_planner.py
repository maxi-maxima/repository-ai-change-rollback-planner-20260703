#!/usr/bin/env python
import argparse,re,pathlib
RISK=[('migration',re.compile(r'migrate|migration|ALTER TABLE|DROP TABLE',re.I)),('secret/config',re.compile(r'API_KEY|SECRET|TOKEN|\.env|config',re.I)),('dependency',re.compile(r'package-lock|requirements|pyproject|Cargo\.toml|go\.mod',re.I)),('workflow',re.compile(r'\.github/workflows|deploy|Dockerfile',re.I))]
def main():
    ap=argparse.ArgumentParser(description='Create a rollback plan from a git diff produced by an AI agent.'); ap.add_argument('diff'); ap.add_argument('--repo-name',default='repository'); ns=ap.parse_args()
    text=pathlib.Path(ns.diff).read_text(encoding='utf-8',errors='ignore'); files=re.findall(r'^diff --git a/(.*?) b/',text,re.M)
    print(f'# Rollback Plan for {ns.repo_name}\n')
    print('## Fast rollback commands\n```bash\ngit status --short\ngit revert --no-edit <merge-or-commit-sha>\n# or, before commit: git restore --source=HEAD -- .\n```\n')
    print('## Risk-ranked touched files')
    chunks=re.split(r'^diff --git ', text, flags=re.M)
    by_file={}
    for chunk in chunks:
        m=re.match(r'a/(.*?) b/', chunk)
        if m: by_file[m.group(1)]=chunk
    for f in files:
        blob=by_file.get(f,'')
        tags=[name for name,rx in RISK if rx.search(f+'\n'+blob)] or ['normal']
        print(f'- `{f}` — {", ".join(tags)}')
    print('\n## Human checklist')
    checks=['Confirm database backups before reverting migrations','Re-run smallest failing test lane','Invalidate caches if config or dependency files changed','Tell reviewers which user-visible behavior is restored']
    for c in checks: print(f'- [ ] {c}')
if __name__=='__main__': main()
