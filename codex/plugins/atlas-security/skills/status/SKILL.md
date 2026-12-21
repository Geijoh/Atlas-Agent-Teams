---
name: status
description: Report current security team progress, completed assignments, evidence and pending gates on request.
---

Use the current conversation and native agent activity. Report active, completed, failed
and pending work by role, approval state, tests and next step. For verbose history use
the optional local lifecycle log. Compute the filename from the working directory:

```sh
python3 -c 'import hashlib, os, pathlib; print(pathlib.Path(os.getenv("CODEX_HOME") or pathlib.Path.home()/".codex")/"atlas-events"/(hashlib.sha256(os.path.realpath(".").encode()).hexdigest()[:20]+".jsonl"))'
```

If present, read only recent entries for atlas_security_compliance_officer, atlas_security_incident_responder, atlas_security_control_reviewer, atlas_security_auditor, atlas_security_threat_analyst. Match start and stop by agent ID.
Logs span sessions. A stop alone does not prove success. Missing logs mean unknown
history. Never start workers, enable hooks or change files for a status request.
