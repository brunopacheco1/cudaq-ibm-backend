# Maintenance policy

Date: 2026-12-18. Status: living document. Why these rules:
[decision 0023](decisions/0023-maintenance-policy.md).
Reader: users who depend on the plugin, contributors, and a future maintainer.
Tags: **[V]** verified (source given), **[U]** unverified.

The maintainer is Bruno Pacheco (GitHub `brunopacheco1`), alone, a few hours a week. Every
promise below is best effort.

## 1. Supported CUDA-Q versions

**Only the latest CUDA-Q minor version is supported.** Each plugin release works with
exactly one CUDA-Q minor version, and its wheel says so (for 0.2.0: `cudaq>=0.17.0,<0.18`).

Why one: the plugin is a C++ library loaded into CUDA-Q, and CUDA-Q does not keep its C++
ABI stable between minor versions. The library built for 0.16 crashes on 0.17 at once
**[V]** [decision 0022](decisions/0022-move-to-cudaq-0-17.md). Two supported versions
would mean two builds, two test runs and two sets of fixes for every release.

Older plugin versions stay on PyPI and GitHub, so `pip` picks a matching one for an older
CUDA-Q. They get no fixes.

| Plugin | CUDA-Q | Status |
|---|---|---|
| 0.2.x | 0.17 | Supported |
| 0.1.0 | 0.16 | No fixes. GitHub Release only; it was never on PyPI under this name |

Patch releases of CUDA-Q (`0.17.1`) are expected to work with the same build **[U]**: CI
tests only the version pinned in the workflows. If one breaks, that is a bug; report it.

How often this matters: CUDA-Q has published a new minor version every 2 to 4 months
(0.14.0 in March, 0.15.0 in July, 0.16.0 in September and 0.17.0 in November 2026)
**[V]** upload dates on https://pypi.org/project/cudaq/#history, read 2026-12-18. So
about four ports a year.

## 2. Porting to a new CUDA-Q minor version

- **Who:** the maintainer. A pull request from anyone is welcome; open an issue first so
  two people do not port at once.
- **When:** the target is a release for the new CUDA-Q version within **6 weeks** of its
  release on PyPI. This is a target, not a promise.
- **How:** follow the 0.17 port as the example
  ([decision 0022](decisions/0022-move-to-cudaq-0-17.md)):
  1. Raise the pins: `cudaq` in `plugin/packaging/pyproject.toml` and the root
     `pyproject.toml`, and the version in `.github/workflows/ci.yml`, `wheels.yml`, the
     docs and `AGENTS.md`.
  2. Build against the new wheel ([development.md](development.md) §6) and run the
     fake-server scripts. Fix what breaks; check CUDA-Q's behaviour in its source at the
     new release tag.
  3. Write a decision record for any change in behaviour.
  4. Release as in §4 with a new minor version of the plugin (0.2 -> 0.3).

Until the port ships, users of the new CUDA-Q have no matching plugin: `pip` keeps their
CUDA-Q at the older version or refuses to install.

## 3. Issues and pull requests

- First reply within **2 weeks**, best effort.
- Bugs with a reproducer on the supported CUDA-Q version come first, then ports, then
  features.
- How to contribute: [CONTRIBUTING.md](../CONTRIBUTING.md). Security problems:
  [SECURITY.md](../SECURITY.md).

## 4. Releases

Only the maintainer makes releases. The steps are in [development.md](development.md) §7;
the rules are:

1. **Release candidate first.** Tag `vX.Y.Zrc1`. CI builds and tests both wheels and
   makes a GitHub pre-release; nothing goes to PyPI.
2. **Hardware check.** The maintainer installs the candidate's wheel in a plain container
   and runs a Bell pair on real IBM hardware (`examples/expectation_from_samples.py
   --target ibm`, [development.md](development.md) §7). He writes the pass mark down before
   the run; earlier releases reached a fidelity of 0.958 and 0.952
   ([architecture.md](architecture.md) §9.8). Contributors do not need IBM access.
3. **Final release.** Tag `vX.Y.Z` on the same commit. CI builds, tests, makes a GitHub
   Release and uploads to PyPI by trusted publishing; the upload waits for the
   maintainer's approval in the GitHub environment `pypi`
   ([decision 0021](decisions/0021-publish-final-versions-to-pypi.md)).

Version numbers: a new minor version (0.2 -> 0.3) for a new CUDA-Q minor version or a
change in behaviour; a patch version (0.2.0 -> 0.2.1) for fixes only. A published file is
never replaced: a broken release is fixed by the next version, and a tag is never moved.

## 5. End of life and handover

- If no release for a new CUDA-Q minor version ships within **6 months** of that CUDA-Q
  release, the README is marked **unmaintained** at the top. Released versions stay
  installable.
- The maintainer is open to moving the repository to a community organization (for
  example one around CUDA-Q). He decides each case. A new home must keep the Apache-2.0
  license, the [NOTICE](../NOTICE) file and the git history. GitHub redirects the old URL
  after a transfer **[U]**; the PyPI project's trusted publisher must then be updated to
  the new repository.
- A new maintainer gets the GitHub repository and is added as an owner of the PyPI project
  `qasm3-qpu-bridge`. Everything else they need is in this repository: the build
  ([development.md](development.md)), the design ([architecture.md](architecture.md)), the
  reasons ([decisions/](decisions/)) and this policy.
