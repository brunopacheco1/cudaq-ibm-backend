# 0021. Publish final versions to PyPI by trusted publishing

Date: 2026-12-18. Status: proposed (Bruno: "Let's publish the package").
Tags: **[V]** verified (source given), **[U]** unverified.

## Context

[Decision 0015](0015-github-release-first-settle-the-name-before-pypi.md) put PyPI after
the name; [0020](0020-rename-to-qasm3-qpu-bridge.md) settled it: `qasm3-qpu-bridge`. A file
on PyPI can never be replaced, only a new version uploaded. PyPI's *trusted publishing*
lets a named GitHub workflow upload without a stored API token **[V]**
https://docs.pypi.org/trusted-publishers/ (read 2026-12-18). A *pending publisher* sets
this up before the project exists; it "does not create a project or reserve a project's
name until it is actually used to publish" **[V]** same site,
`creating-a-project-through-oidc`.

## Options

- **A.** A job in `wheels.yml` uploads the tested wheels, by trusted publishing.
- **B.** Bruno uploads by hand with `twine` and an API token.

## Decision

**A**, for final versions only (`0.2.0`, not `0.2.0rc1`): a release candidate stays on
GitHub as the last test before a step that cannot be undone. The job runs in the GitHub
environment `pypi`, whose required reviewer (Bruno) approves each upload.

The first version on PyPI is `0.2.0`: `0.1.0` is taken by the `cudaq-ibm` release on
GitHub, and the import name changed, which breaks the old one.

## Consequences

- No token to keep or leak; the upload comes only from this repository's `wheels.yml`.
- Only wheels for Linux x86_64 and aarch64; no source distribution (it would need the
  CUDA-Q headers to build).
- The wheel declares `cudaq>=0.16.0,<0.17`, exactly what CI tests. CUDA-Q 0.17 support
  comes as a later version.
- Bruno still makes every tag; an agent never uploads.

## Revisit when

A wheel for macOS, or a second maintainer who needs upload rights.
