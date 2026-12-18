# Contributing to qasm3-qpu-bridge

Thank you for helping. This is a small project with one maintainer (Bruno Pacheco), who
works on it a few hours a week. It is also a learning project, so clear explanations are as
welcome as code.

How the project is maintained (supported CUDA-Q versions, ports, releases, response times,
end of life): [docs/maintenance.md](docs/maintenance.md). Security problems: do not open an
issue, see [SECURITY.md](SECURITY.md).

## 1. Before you start

- **Bugs**: open an issue with the CUDA-Q version
  (`python -c "import cudaq; print(cudaq.__version__)"`), the plugin version
  (`pip show qasm3-qpu-bridge`), the kernel, what you expected and what happened.
  Never paste an API key, a CRN or an IAM token. The plugin never logs them, but check
  before you paste.
- **Small fixes** (typos, docs, a clear bug with a test): open a pull request directly.
- **Anything larger** (a new feature, support for a new CUDA-Q version, a change of
  behaviour): open an issue first and wait for an answer, so no work is lost on a direction
  the project will not take.

## 2. Who decides what

| Area | Who |
|---|---|
| Plumbing: C++ HTTP/JSON code, CMake, target YAML, Python test infrastructure (fake server, run scripts), CI, docs, ports to a new CUDA-Q version | Anyone; the maintainer reviews |
| The quantum side: gate rewrite rules in `plugin/Qasm2ToIsa.h`, routing and layout choices | The maintainer decides. A new rule needs its derivation in the pull request and a case in `kRuleCases` of `plugin/tests/test_qasm2_to_isa.cpp`, which proves it up to global phase |
| Choices that are hard to reverse (supported versions, names, what the plugin refuses) | The maintainer, recorded in [docs/decisions/](docs/decisions/) |
| Runs on real IBM hardware | The maintainer. Contributors do not need IBM access: the fake IBM server covers everything else |

## 3. Build and test

You need Linux with `g++` (C++20), `git` and Python 3.11 to 3.14. Full guide:
[docs/development.md](docs/development.md) §6 and §7.

```bash
# Python tests (prototype, observe guard, fake server)
pip install -e ".[test]" && pytest -q

# Gate rewrite unit test: no CUDA-Q needed
g++ -std=c++20 -Wall -Wextra -Werror -I plugin plugin/tests/test_qasm2_to_isa.cpp -o /tmp/test_isa && /tmp/test_isa

# The plugin, built against the pip wheel, run against the fake IBM server (never the real one)
pip install cudaq==0.17.0 fastapi uvicorn python-multipart
plugin/build_against_wheel.sh
python3 tests/fake_ibm_server.py 62455 &
python3 tests/run_fake_ibm.py            # eight OK lines
python3 tests/run_fake_ibm_results.py    # 26 OK lines
python3 tests/run_fake_ibm_errors.py     # 15 OK lines
```

CI runs these checks, and builds and tests the wheels, on every pull request
(`.github/workflows/ci.yml` and `wheels.yml`).

## 4. What a pull request needs

- A branch and a pull request. Nobody pushes to `main`.
- Green CI. Do not skip or disable a test to get there; if a test is wrong, say so in the
  pull request.
- A test for a bug fix or new behaviour: a fake-server case in `tests/`, or a C++ unit test
  in `plugin/tests/`.
- Docs in the same pull request:
  - [docs/architecture.md](docs/architecture.md) when the plugin's behaviour changes. Code
    comments cite its section numbers (`§3.1`), so keep them stable.
  - A new record in [docs/decisions/](docs/decisions/) for a choice that someone will later
    ask "why?" about. Never edit an accepted record; write a new one that supersedes it.
  - The conventions are in [docs/README.md](docs/README.md): simple, direct English; tag
    claims **[V]** verified (with the source) or **[U]** unverified. Check CUDA-Q behaviour
    against its source at the release tag, not from memory.
- C++20, formatted with the repository's `.clang-format`. Keep `plugin/Qasm2ToIsa.h` free of
  I/O and CUDA-Q includes, so its test builds with plain `g++`.
- Files adapted from CUDA-Q keep NVIDIA's header and add
  "Modifications copyright (c) <year> <your name>. Adapted from ..." (Apache-2.0 §4).
  Keep [NOTICE](NOTICE).
- No credentials anywhere: not in code, tests, logs, commits or issues. They come only from
  `IBM_QUANTUM_API_KEY` and `IBM_QUANTUM_CRN` (or a git-ignored `.env`).

## 5. Sign off your commits (DCO)

Every commit from a contributor other than the maintainer carries a `Signed-off-by:` line with your real name and
email, as in CUDA-Q:

```bash
git commit -s -m "Retry the results request on HTTP 502"
```

With it you state that you wrote the change, or have the right to submit it, under the
project's license, as the [Developer Certificate of Origin 1.1](https://developercertificate.org/)
says. A pull request without it waits until its commits are signed off
(`git rebase --signoff main`, then push again).

## 6. Merging and releases

- The maintainer merges with **Squash and merge**: one commit per pull request on `main`,
  with you as its author.
- Only the maintainer creates tags and releases. PyPI uploads run from CI by trusted
  publishing and wait for his approval. Details: [docs/maintenance.md](docs/maintenance.md) §4.

## 7. AI coding agents

Agents follow [AGENTS.md](AGENTS.md). Their pull requests meet the same rules as anyone's,
and the person behind the pull request is responsible for it. An agent never adds a
`Signed-off-by:` line: it is a person's statement, so that person adds it after reading
the change.

## License

By contributing you agree that your contribution is licensed under the
[Apache License 2.0](LICENSE), the license of this project.
