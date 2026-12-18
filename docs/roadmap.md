# Roadmap

Date: 2026-11-12. Status: living document. Update it when a milestone or risk changes.
Reader: Bruno.
Tags: **[V]** verified (source given), **[U]** unverified.

The plan follows [decision 0001](decisions/0001-cudaq-routes-helper-rewrites-gates.md). Effort is
rough, for part-time work. Each milestone is shippable.

## 1. Milestones

| # | Deliverable | Effort | Done when | Status |
|---|---|---|---|---|
| M0 | Dev environment: CUDA-Q 0.16.0 source build in NVIDIA's dev container; build and run the `mock_rest` reference plugin | 1-2 days | `mock_rest` sample runs end to end | **Done** 2026-11-08 (Podman, [decision 0002](decisions/0002-build-in-linux-dev-container.md)). The ABI check moved to M4. |
| M1 | `ibm` plugin: YAML (no mapping yet), IAM auth, job POST/poll/results, hex decoding; fake IBM server | 2-3 days | Bell pair end to end against the fake server | **Done** 2026-11-08, PR #1. Result `{ 01:1 10:2 }`. |
| M2 | `qasm2ToIsaQasm3` gate rewrite with unit tests; first real Bell pair on `ibm_fez` qubits 0-1 | 3-5 days | Hardware counts match the Python prototype | **Done** 2026-11-09. Rules h, cx (PR #2) and z, y, rx, ry, u3 (derived by Bruno, PR #4). Bell on `ibm_fez`: `{ 00:495 11:449 01:39 10:17 }`, 94.4% correlated (prototype: 95.1%). |
| M3 | Routing: fetch configuration and properties, prune, noise-aware numbering, device file, `qubit-mapping` in YAML, label -> IBM qubit assignment; fake server checks 2-qubit gates against the real coupling map | 3-5 days | 5-qubit GHZ on hardware; 20-qubit GHZ accepted by the fake server | **Done** 2026-11-10, PR #7 (decisions [0009](decisions/0009-route-with-cudaq-then-assign-qubits.md) to [0012](decisions/0012-root-by-best-region-best-first-numbering.md)). GHZ-5 on `ibm_fez`: 81.2% of 1000 shots in `00000` or `11111` with the first root rule, **90.5%** after decision 0012. Out-of-order measurement kernel: 98.0% of 200 shots correct, twice. GHZ-20 accepted by the fake server with 28 `cz`. How it works and what the runs showed: [architecture.md](architecture.md) §9. |
| M4 | Packaging: wheels (Linux x86_64, aarch64), ABI check against pip `cudaq`, `--install-nvqpp`, README, CI (build in dev container, run fake-server tests) | 2-3 days | `pip install` then `cudaq.set_target("ibm")` works | **Done** 2026-11-11, PRs #14 to #21 (decisions [0013](decisions/0013-build-against-the-pip-wheel.md) to [0019](decisions/0019-no-observe-in-the-first-release.md)). It grew beyond packaging: CI builds the plugin against the pip wheel and compares its results with CUDA-Q's simulator through a simulating fake server; idle qubits keep their bits; `emulate=True` and `observe` are refused with a clear error; `examples/expectation_from_samples.py` computes expectation values from `sample` counts (Bruno). The plugin is a wheel, `cudaq-ibm`, for Linux x86_64 and aarch64, built in the `manylinux_2_28` image and tested as installed. First release: [v0.1.0rc1](https://github.com/brunopacheco1/qasm3-qpu-bridge/releases/tag/v0.1.0rc1). From that wheel in a plain container, a Bell pair on `ibm_fez`: fidelity **0.958 ± 0.005** ([architecture.md](architecture.md) §9.8). CI built against the wheel, not in the dev container. |
| M5 | Optional: `transport=qrmi` using the bundled `libqrmi` ([decision 0007](decisions/0007-qrmi-later-not-in-v1.md)); upstream PRs ([upstream.md](upstream.md): token refresh in `Future.cpp`, `RestClient` TLS default, native IBM basis patterns, `mapping_v2p` export, fake IBM server) | 1-2 weeks | PRs opened with DCO sign-off | Not started |

## 2. Next steps

1. Upstream: the first issue is open since 2026-11-10,
   [NVIDIA/cuda-quantum#5882](https://github.com/NVIDIA/cuda-quantum/issues/5882) ([upstream.md](upstream.md) #5). Follow the answer.
   The second, a feature request, is open since the same day:
   [NVIDIA/cuda-quantum#5886](https://github.com/NVIDIA/cuda-quantum/issues/5886) ([upstream.md](upstream.md) #1,
   `getHeaders()` on every poll). Follow the answer; the pull request comes after it.
2. After M4: use the release (`v0.1.0`) and collect what breaks. Open items: a macOS
   wheel ([decision 0014](decisions/0014-first-release-for-linux-x86-64-and-aarch64.md));
   PyPI: the workflow uploads final versions by trusted publishing
   ([decision 0021](decisions/0021-publish-final-versions-to-pypi.md)); Bruno sets up the
   publisher on pypi.org and tags the first release under the new name (`v0.2.0`, for CUDA-Q
   0.17 only: [decision 0022](decisions/0022-move-to-cudaq-0-17.md));
   `emulate=True` and `observe` once CUDA-Q's announced change to `sample` and `observe`
   is out (decisions [0018](decisions/0018-refuse-emulate.md) and
   [0019](decisions/0019-no-observe-in-the-first-release.md)); `nvq++` with the plugin,
   never tried; the CMake build in the dev container after the M4 edit of
   `plugin/CMakeLists.txt`, to run once.
3. M5 (optional): see the table above.
4. Later, if results matter: a label search that prefers low numbers, and a better forecast
   ([architecture.md](architecture.md) §9.8).
5. From the limit probes of 2026-11-12 ([architecture.md](architecture.md) §8 item 9).
   Candidates, none decided; Bruno picks:
   - Plumbing, small: **done** 2026-11-12 (quality step 1, [architecture.md](architecture.md)
     §8 item 9, "Changed after the probes"): NaN and infinite angles and `reset` are
     refused before a job is sent; a reply that is not JSON or lacks a field names the
     request; a `url` that ends in `/` works; a `mapping_file` without qubits says so; fewer
     samples than shots and an unknown job status give a warning. The chip without `cz`
     already had a clear message.
   - Plumbing, larger: the order of the shots (`get_sequential_data()`) is **done**
     2026-11-12 (quality step 3). Named measurement results are left out: CUDA-Q deprecates
     them in `sample` and points to `cudaq.run`, which this target does not support
     ([architecture.md](architecture.md) §8 item 9). Trying the results request again after
     a transient error is **done** 2026-11-12 (quality step 2,
     [architecture.md](architecture.md) §2.2; only the results, as CUDA-Q's qBraid helper
     does). The job POST and the wait loop are CUDA-Q's ([upstream.md](upstream.md) #13).
   - Quantum side (Bruno): rules for `s`, `sdg`, `t`, `tdg`, which makes `my` work;
     `reset` (does IBM take it in a circuit of native gates? **[U]**); why `mx` fails in
     our pipeline.
   - Hardware: the limits run of 2026-11-12 is done ([architecture.md](architecture.md)
     §9.8 run 5). What it opens, all Bruno's to decide (layout and the quantum side):
     whether links with a high `cz` error and qubits with a high readout error should be
     dropped like broken ones. The traced run of the same day (§9.8 run 6) speaks for it
     and shows its limit: a 40-qubit chain ran over a link with a `cz` error of 10.97% and
     two qubits with readout errors of 8.54% and 11.72%, but the weakest qubit of the run
     has 0.39% in IBM's calibration data, and the forecast from that data was about twice
     the result. The break of run 5 at one pair did not come back. Open with it: where to
     set a threshold, and what to do when too few qubits pass;
     why 101 equal `cx` lose more than their per-gate error says. Not run: IBM's answer
     to a 6th job in a minute (`--parts rate-limit`).
   - Releases: **done** 2026-11-12. Bruno chose a final GitHub Release before PyPI
     (decision card, same day; PyPI waits for the name, [decision 0015](decisions/0015-github-release-first-settle-the-name-before-pypi.md)).
     `v0.1.0rc2` carries the fix for `mz` on 50 or more qubits and quality steps 1 to 4;
     from its wheel a Bell pair on `ibm_fez` reached fidelity 0.952 ± 0.005
     ([architecture.md](architecture.md) §9.8 run 7). `v0.1.0` is the same code.

## 3. Open risks

Evidence is in the linked decision records.

| Risk | Status | Plan |
|---|---|---|
| Physical qubit ids compacted by CUDA-Q | **[V]** reproduced: a routed qubit 9 arrives as 5 ([architecture.md](architecture.md) §9.2); routing borrows qubits often | Assignment search in `Layout.h` ([decision 0009](decisions/0009-route-with-cudaq-then-assign-qubits.md)); upstream fix ([upstream.md](upstream.md) #5) |
| Routing quality | **[V]** GHZ-20 on `ibm_fez`: 3 swaps with `placement=auto search=sabre`, 44 with CUDA-Q's default (architecture §9.6) | Noise-aware router later, if it matters |
| Tests check gates and links, not results | Closed 2026-11-10 **[V]**: the fake server simulates the circuit, and CI compares 26 kernels with CUDA-Q's simulator ([architecture.md](architecture.md) §7). Left: no noise in the simulator, and the mirror-image limit described there | Hardware run at the end of each milestone |
| `emulate=True` and `observe` on the `ibm` target | **[V]** 2026-11-10: both are refused with a clear error, before any job is sent ([architecture.md](architecture.md) §8 item 7). On CUDA-Q 0.17 `observe` is refused by the Python package instead ([decision 0022](decisions/0022-move-to-cudaq-0-17.md)). Before M4 emulation failed inside CUDA-Q and `observe` failed or crashed Python ([decision 0019](decisions/0019-no-observe-in-the-first-release.md)) | Not supported in this release (decisions [0018](decisions/0018-refuse-emulate.md) and [0019](decisions/0019-no-observe-in-the-first-release.md)). Expectation values from `sample` counts: `examples/expectation_from_samples.py`. Decide again after CUDA-Q's change to `sample` and `observe` |
| CUDA-Q will change `sample` and `observe` | **[V]** `import cudaq` 0.16.0 prints a `FutureWarning` saying so; the page it links has no details yet (read 2026-11-10). A concrete change was in review on 2026-11-10: NVIDIA/cuda-quantum PR 5875, by a maintainer. By its description kernels will need an explicit `cudaq.record(...)`, the router stops producing `mapping_reorder_idx`, and a `ServerHelper` gets the recorded qubits; whether those are device ids is **[U]** | Watch the release notes; the bit-order rule in [decision 0010](decisions/0010-measure-all-then-keep-measured-bits.md) depends on today's `sample` contract, and the result checks in CI will show at once if it breaks. Read the PR before any design of `emulate` or `observe` |
| Kernel with an idle qubit returns a shorter bit string | Closed 2026-11-10 **[V]**: `dqe` removed from the pipeline; six kernels with idle qubits in the CI result checks ([architecture.md](architecture.md) §8 item 6) | Cost: an idle qubit takes a chip qubit and a readout |
| The forecast behind the root rule overstates results | **[V]** 2026-11-10, two GHZ-5 runs on `ibm_fez`: old rule 81.2% (forecast 82.9%), new rule ([decision 0012](decisions/0012-root-by-best-region-best-first-numbering.md)) 90.5% (forecast 95.0%). The rule picks better qubits; the number it prints is a few points too high. The label search also took qubit 125 (number 14) where a cheaper chain fits (architecture §9.8). 2026-11-12, run 6: a forecast from IBM's calibration data for a whole GHZ chain was about twice the result (20 qubits: 76.4% against 45.4%; 40 qubits: 36.4% against 17.1%), and the weakest qubit had a calibrated readout error of 0.39% | Treat the logged forecast as an upper bound that gets looser with width. Later, if it matters: next step 4 |
| Label -> qubit search refuses large circuits | **[V]** fine up to about 100 qubits (architecture §8 item 5) | Goes away when upstream passes the layout ([upstream.md](upstream.md) #5) |
| A failed request while waiting loses a job that is paid for | **[V]** 2026-11-12, fake server: one HTTP 500 during the wait ends `sample`; nothing tries again ([architecture.md](architecture.md) §8 item 9) | For jobs that matter: `sample_async`, keep `str(future)`, ask again. Upstream: [upstream.md](upstream.md) #13 |
| IBM takes 5 jobs per minute per user | **[V]** IBM REST reference, read 2026-11-12. The plugin does not wait and try again: the 6th job fails, and a `sample` over a list of argument sets loses the answers before it **[V]** fake server, same day. IBM's real reply **[U]** | Keep a list of argument sets to 5, or space the jobs. A hardware check costs no QPU time if the 6th job is refused |
| The released wheel `v0.1.0rc1` cannot compile a kernel with `mz` on 50 or more qubits | **[V]** 2026-11-12, probes `s_x_pattern_with_mz_050` and three more ([architecture.md](architecture.md) §8 item 9). Fixed in `v0.1.0rc2` and later | With `v0.1.0rc1` only: leave the `mz` out. Use `v0.1.0` |
| A result with the wrong shape and no error | **[V]** 2026-11-12: extra bits for a gate with 3 or more controls in a kernel without `mz` (CUDA-Q does this for every hardware target); named measurement results come back as one register ([architecture.md](architecture.md) §8 item 9) | Write the `mz`. Named results: next step 5 |
| Real `/properties` differs from the FakeFez snapshot | **[V]** 2026-11-10: real `ibm_fez` data parses with 0 unreadable entries; it has no "operational" item per qubit, and marks stale benchmarks with an error of 1 (architecture §3.7) | The plugin stops rather than guess, and leaves out what has an error of 1 ([decision 0011](decisions/0011-stop-when-properties-cannot-be-read.md)) |
| Plugin ABI vs pip `cudaq` | **[V]** for Linux x86_64 and aarch64, 2026-11-11: built against the pip wheel of `cudaq` 0.16.0, the plugin loads into pip `cudaq` 0.16.0 and 0.16.0.post1 and passes the fake-server cases. **[V]** 2026-12-18: the same library crashes on `cudaq` 0.17.0 at once, so each CUDA-Q minor release needs its own build; from 0.2.0 the wheel is for 0.17 only ([architecture.md](architecture.md) §8 item 4). macOS **[U]** | Workflow `wheels` on every pull request, for every supported `cudaq` release; the dev container build stays as the fallback ([decision 0013](decisions/0013-build-against-the-pip-wheel.md)). macOS later |
| Dev container image pinned by a digest NVIDIA may delete | **[V]** tags already gone | Build our own image if the digest disappears |
| CUDA-Q pass names are an internal API | **[U]** | Pin `cudaq-version` |
| Rewrite rules on hardware | **[V]** h, cx and x ran on `ibm_fez`; on 2026-11-11 `sdg` followed by `h` (the Y-basis change of the example) and, in one 10-qubit job, rx, ry, z and y: every qubit gave its expected bit in 97.5% to 99.7% of 1000 shots, mark 85% ([architecture.md](architecture.md) §9.8 run 4). `ruleU3` cannot run for users: CUDA-Q always splits `u3` before the plugin (architecture §6, checked 2026-12-18; Bruno keeps the rule, no hardware run); a few fixed angles, one run | Unit tests compare the matrices at several angles. Run `tests/run_ibm_hardware_gates.py` again after a change to `Qasm2ToIsa.h`; Bruno starts it and sets the mark before |
| Token expiry during long queue waits | **[V]** accepted for v1 | [decision 0004](decisions/0004-accept-token-expiry-in-v1.md); upstream #1 |
| `RestClient` traps (JSON only, logs bodies, TLS off) | **[V]** worked around | [decision 0005](decisions/0005-iam-login-with-libcurl.md); upstream #2, #3 |
| IBM API drift (service renamed; legacy names until 2026-11-21) | **[V]** | Watch the changelog; the fake server must follow |
| `check-ibm` lit test likely fails without credentials | Closed 2026-11-11: the test was removed, never run ([architecture.md](architecture.md) §8 item 3) | The fake-server scripts cover what it checked |
| No macOS wheel: on a Mac the plugin runs only in a Linux container | Open ([decision 0014](decisions/0014-first-release-for-linux-x86-64-and-aarch64.md)) | Later, when someone needs it |
| The package name `cudaq-ibm` contains "IBM" | Closed 2026-12-18: renamed to `qasm3-qpu-bridge` ([decision 0020](decisions/0020-rename-to-qasm3-qpu-bridge.md)). IBM's answer to Bruno's question is still pending | Read IBM's answer when it comes; a PyPI name is only held once the first file is uploaded |
