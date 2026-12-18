# Copyright (c) 2026 Bruno Pacheco.
# Licensed under the Apache License 2.0.
"""Refuse `cudaq.observe` on the `ibm` target with a clear error.

Why in Python: up to CUDA-Q 0.16 the C++ plugin refused observe in
`getPipelineSubstitutions`, which CUDA-Q called at every launch. CUDA-Q 0.17
calls it once, at `set_target`, and nothing of ours runs between
`cudaq.observe` and CUDA-Q's compiler, which then fails ("Quake lowering
failed") or crashes Python (a 5-qubit star). See docs/decisions/0019.

`install` wraps `cudaq.observe` and `cudaq.observe_async`. The wrappers only
look at the current target: on any other target they call CUDA-Q unchanged.
They cover `cudaq.observe(...)` and `from cudaq import observe` after
`import cudaq` (the entry point runs inside `import cudaq`), not C++ code
built with nvq++.
"""

import functools

MESSAGE = ("IBM: cudaq.observe is not supported on the 'ibm' target yet. "
           "Use cudaq.sample: rotate the qubits into the measurement basis "
           "of each term of the observable, and compute the expectation "
           "value from the counts.")

TARGET = "ibm"


def _guard(cudaq, original):
    @functools.wraps(original)
    def guarded(*args, **kwargs):
        if cudaq.get_target().name == TARGET:
            raise RuntimeError(MESSAGE)
        return original(*args, **kwargs)

    guarded.__qasm3_qpu_bridge_guard__ = True
    return guarded


def install(cudaq) -> None:
    """Wrap cudaq.observe and cudaq.observe_async. Calling it twice is fine."""
    for name in ("observe", "observe_async"):
        original = getattr(cudaq, name, None)
        if original is None or getattr(original, "__qasm3_qpu_bridge_guard__",
                                        False):
            continue
        setattr(cudaq, name, _guard(cudaq, original))
