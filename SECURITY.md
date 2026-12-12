# Security and privacy policy

RoadWise is a student research prototype. This public repository must not contain secrets, private datasets, credentials, or sensitive road footage.

## Never commit

- Passwords, API keys, access tokens, cookies, private keys, or any .env / .env.* file.
- Kaggle API credentials (kaggle.json), service-account files, cloud credentials, or private SSH/TLS keys.
- Personal identifiers or private user data.
- Dataset archives or imagery unless the licence explicitly permits redistribution.
- Model weights or exported binaries unless distribution rights and repository needs have been reviewed.
- Private road footage or unredacted footage containing identifiable people or vehicle number plates.
- Runtime outputs, model caches, virtual environments, or temporary Gradio tunnel binaries.

## Repository safeguards

The root .gitignore excludes .env files (while allowing an explicitly reviewed .env.example), credential patterns, private datasets, model weights, archives, video files, and generated outputs. This is a safeguard, not a substitute for checking each commit.

Before pushing changes, review:
- git status --short
- git status --ignored
- git check-ignore -v .env .env.local kaggle.json models/damage_best.pt
- git ls-files

Never paste credentials into source files, notebooks, README files, issue comments, or commit messages.

## If a secret is exposed

1. Revoke or rotate it immediately at the issuing service.
2. Remove it from the repository and assess whether history also needs remediation.
3. Review recent repository activity and access.
4. Do not assume deleting the visible file invalidates a leaked credential.

## Reporting

For a suspected security or privacy issue, contact the repository owner through GitHub privately rather than publishing the sensitive details in a public issue.
