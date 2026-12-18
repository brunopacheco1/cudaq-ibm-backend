# 0023. Maintenance policy: latest CUDA-Q only, ports within 6 weeks, hardware check before a final release

Date: 2026-12-18. Status: accepted (Bruno: "do all as recommended", 2026-12-18).
Tags: **[V]** verified (source given), **[U]** unverified.

## Context

From 0.2.0 the plugin is on PyPI, so other people may depend on it. Each CUDA-Q minor
version needs its own build: the library built for 0.16 crashes on 0.17 **[V]**
[decision 0022](0022-move-to-cudaq-0-17.md). CUDA-Q has shipped a minor version every 2 to
4 months (0.14.0 2026-03-16, 0.15.0 2026-07-02, 0.16.0 2026-09-12, 0.17.0 2026-11-16)
**[V]** PyPI upload dates, read 2026-12-18. The maintainer has 4 to 5 hours a week, and
the plugin may later move to a community home. Without written rules, nobody knows who
ports to 0.18, when, or what happens if nobody does.

## Options and decisions (Bruno, 2026-12-18; each the recommended option)

1. **Support window:** latest CUDA-Q minor only / latest and previous (two builds per
   release). Chosen: **latest only**. Older plugin versions stay installable, without fixes.
2. **Port deadline:** best-effort target of **6 weeks** after a CUDA-Q release; no promise.
3. **Who ports:** **the maintainer**; pull requests from anyone welcome.
4. **Response time:** best effort, **first reply within 2 weeks** for issues and pull
   requests.
5. **Hardware check:** **required before a final release**: a Bell pair on real IBM
   hardware from the release candidate's wheel, run by the maintainer with a mark set
   before the run. So every final release has a release candidate first.
6. **Contributor sign-off:** **DCO `Signed-off-by:` required** on commits from contributors
   other than the maintainer, as in CUDA-Q.
7. **End of life and handover:** if no release for a new CUDA-Q minor version ships within
   **6 months**, the README says "unmaintained". Moving the repository to a community
   organization: open, decided case by case.

Also: security reports go through GitHub's private vulnerability reporting (`SECURITY.md`),
which Bruno turns on in the repository settings.

## Consequences

- The rules live in [maintenance.md](../maintenance.md), [CONTRIBUTING.md](../../CONTRIBUTING.md)
  and [SECURITY.md](../../SECURITY.md).
- About four ports a year, each a few hours of plumbing plus one hardware run (one small job).
- Users of a new CUDA-Q wait up to 6 weeks (target) for a matching plugin; `pip` keeps
  them on the older CUDA-Q meanwhile.
- DCO is checked by the maintainer in review; no bot enforces it **[U]** whether one is
  needed.

## Revisit when

CUDA-Q keeps its C++ ABI stable across minor versions (then one build could serve two);
a second maintainer joins; or the repository moves.
