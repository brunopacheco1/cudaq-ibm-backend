# Security

## Report a problem privately

Do not open a public issue for a security problem. Use GitHub's private reporting:
**Security → Report a vulnerability**, or
https://github.com/brunopacheco1/qasm3-qpu-bridge/security/advisories/new.
Only the maintainer sees the report.

Examples of what to report this way:

- The plugin logs, prints or sends an IBM API key, CRN or IAM token anywhere it should not.
- A call the plugin makes itself does not check the server's TLS certificate.
- A downloaded wheel or a PyPI file that does not come from this repository's workflow.

If you leaked your own IBM API key (for example in an issue or a log), revoke it in your
IBM Cloud account first; deleting the text is not enough.

## What to expect

The maintainer works on this project a few hours a week. You get a first reply within
2 weeks, best effort. A fix ships in a new version
([docs/maintenance.md](docs/maintenance.md) §4); the advisory is published after the fix.

## Supported versions

Only the latest release gets fixes. It supports one CUDA-Q minor version
([docs/maintenance.md](docs/maintenance.md) §1).
