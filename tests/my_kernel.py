# Copyright (c) 2026 Bruno Pacheco.
# Licensed under the Apache License 2.0.

"""A `my` kernel with ONE certain answer that shows a wrong s/sdg rule.

`my` measures along Y. CUDA-Q writes it as `sdg`, `h`, then a normal
measurement, and adds that `sdg` after its last decomposition step, so the
plugin receives the text `sdg` and must rewrite it (plugin/Qasm2ToIsa.h).
A `s` or `t` written in a kernel never reaches the plugin as such: CUDA-Q
turns it into `rz` first (checked with CUDA-Q 0.17.0, 2026-12-18).

Four qubits, each put on the Y axis and then measured with `my`:

    +i = (|0> + i|1>)/sqrt(2) gives 0,   -i = (|0> - i|1>)/sqrt(2) gives 1.

Two qubits reach +i/-i with h and s/sdg, two with rx alone, so a wrong sdg
rule cannot be hidden by the same mistake in the preparation. A sdg rule
with the wrong sign (that is, an s) flips both answers; a half angle or a
missing sdg makes them coin flips. On hardware noise costs a qubit a few
percent, a wrong rule half of its shots or all of them.

All qubits use `my`: a kernel that mixes `mz` and `my` does not compile on
this target (CUDA-Q: "unsupported mid-circuit measurement", 2026-12-18).

Used by tests/run_fake_ibm_results.py (free, in CI) and by
tests/run_ibm_hardware_gates.py --kernel my (real hardware). No side effects.
"""

import math

PI = math.pi

# (what the qubit checks, the bit `my` must give, its gates in circuit order)
CASES = [
    ("h, s gives +i", 0, [("h",), ("s",)]),
    ("h, sdg gives -i", 1, [("h",), ("sdg",)]),
    ("rx(-pi/2) gives +i", 0, [("rx", -PI / 2)]),
    ("rx(pi/2) gives -i", 1, [("rx", PI / 2)]),
]

EXPECTED = "".join(str(bit) for _, bit, _ in CASES)   # qubit 0 first


def ops() -> list[tuple]:
    """The kernel as data, in the form tests/run_fake_ibm_results.py uses:
    (gate, angles..., qubit)."""
    return [(gate[0], *gate[1:], k)
            for k, (_, _, gates) in enumerate(CASES) for gate in gates]


def build(cudaq):
    """The CUDA-Q kernel: one qubit per entry of CASES, then my on all."""
    kernel = cudaq.make_kernel()
    q = kernel.qalloc(len(CASES))
    for name, *args in ops():
        *angles, k = args
        getattr(kernel, name)(*angles, q[k])
    kernel.my(q)
    return kernel


def share_per_qubit(counts: dict[str, int]) -> list[float]:
    """For each qubit, the share of shots that gave its expected bit."""
    shots = sum(counts.values())
    return [sum(n for bits, n in counts.items() if bits[k] == want) / shots
            for k, want in enumerate(EXPECTED)]
