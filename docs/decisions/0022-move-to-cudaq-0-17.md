# 0022. Move to CUDA-Q 0.17 only; refuse `observe` in Python; calibration once per `set_target`

Date: 2026-12-18. Status: accepted.
Tags: **[V]** verified (source given), **[U]** unverified.

## Context

CUDA-Q 0.17.0 came out on 2026-11-16 **[V]** PyPI upload time. Version 0.1.0 of this
plugin does not work with it **[V]** pip `cudaq` 0.17.0, fake IBM server, 2026-12-18:

1. `pip install` refuses: the wheel asks for `cudaq<0.17`.
2. The core libraries moved from `<site-packages>/lib` to the new `cudaq-core` package,
   `cudaq_core/cudaq/core/lib`; `build_against_wheel.sh` did not find them.
3. `set_target("ibm")` failed: "remote_rest is not a valid QPU name". 0.17 loads
   `libcudaq-rest-qpu.so` only if the target file lists it under `plugin-libraries`
   **[V]** `runtime/cudaq/platform/qpu_utils.cpp` and `cudaq/lib/Targets/iqm/iqm.yml` at
   tag 0.17.0.
4. The library built for 0.16 crashes on 0.17 at once (C++ ABI). One build cannot serve
   both releases.
5. CUDA-Q 0.17 computes a QPU's compile target once, when the target is set
   (`quantum_platform::addQPU`), so `getPipelineSubstitutions` runs once per `set_target`,
   not at every compile **[V]** `runtime/cudaq/platform/quantum_platform.cpp` at 0.17.0, and
   the plugin's log. Two effects:
   - The refusal of `cudaq.observe` in that method (decision 0019) never runs; observe
     fails again inside CUDA-Q ("Quake lowering failed") or crashes Python (5-qubit star).
     No other plugin code runs before the compiler, and the target file has no switch to
     turn observe off **[V]** `CompileTarget.h`, `Compiler.cpp` at 0.17.0.
   - Chip calibration and the qubit numbering are read at `set_target` and kept for the
     whole session (0.16: at every compile, kept 60 s).

## Options and decisions (Bruno, 2026-12-18)

- **Releases:** 0.17 only / both 0.16 and 0.17 (two builds) / stay on 0.16.
  Chosen: **0.17 only**. Version 0.1.0 stays the release for 0.16.
- **observe:** a Python guard in the package / document only / document and report to
  NVIDIA. Chosen: **Python guard**. `qasm3_qpu_bridge/observe_guard.py` wraps
  `cudaq.observe` and `cudaq.observe_async`; on the `ibm` target they raise the same clear
  error as before, on any other target they call CUDA-Q unchanged. The package's
  `register()` (run by `import cudaq` through the `cudaq.backends` entry point) installs it.
- **Calibration freshness:** once per `set_target`, documented / refresh after each job.
  Chosen: **once per `set_target`, documented**. To use newer calibration, call
  `cudaq.set_target("ibm", ...)` again.

## Consequences

- Pins: `cudaq>=0.17.0,<0.18` for the wheel and the prototype; CI and `wheels.yml` test
  0.17.0 only. The target file names `libcudaq-rest-qpu.so` in `plugin-libraries`.
- The guard does not cover C++ programs built with `nvq++`: there `observe` on `ibm` still
  fails inside CUDA-Q **[U]** not tried. It also wraps a CUDA-Q function, so a CUDA-Q
  change to `observe` may need a change here; `tests/test_observe_guard.py` and
  `tests/run_fake_ibm.py` check it.
- A long session routes on the calibration of its `set_target`.

## Revisit when

CUDA-Q gives remote targets a per-launch hook again, or announces its change to `sample`
and `observe`; or a new CUDA-Q minor release (each needs its own build).
