# Copyright (c) 2026 Bruno Pacheco.
# Licensed under the Apache License 2.0.
"""The observe guard of the Python package (docs/decisions/0022).

No CUDA-Q needed: a stand-in object plays `cudaq`. The end-to-end check with the
built plugin is in tests/run_fake_ibm.py.
"""

import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

GUARD_FILE = (Path(__file__).resolve().parent.parent / "plugin" / "packaging" /
              "qasm3_qpu_bridge" / "observe_guard.py")


def load_guard():
    spec = importlib.util.spec_from_file_location("observe_guard", GUARD_FILE)
    guard = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(guard)
    return guard


def fake_cudaq(target):
    calls = []
    fake = SimpleNamespace(
        target=target,
        observe=lambda *a, **k: calls.append(("observe", a, k)) or "result",
        observe_async=lambda *a, **k: calls.append(("async", a, k)) or "future",
    )
    fake.get_target = lambda: SimpleNamespace(name=fake.target)
    return fake, calls


@pytest.mark.parametrize("name", ["observe", "observe_async"])
def test_refused_on_ibm(name):
    guard = load_guard()
    cudaq, calls = fake_cudaq("ibm")
    guard.install(cudaq)
    with pytest.raises(RuntimeError, match="not supported on the 'ibm' target"):
        getattr(cudaq, name)("kernel", "op")
    assert calls == []


def test_other_targets_untouched():
    guard = load_guard()
    cudaq, calls = fake_cudaq("qpp-cpu")
    guard.install(cudaq)
    assert cudaq.observe("kernel", "op", shots_count=5) == "result"
    assert cudaq.observe_async("kernel", "op") == "future"
    assert calls == [("observe", ("kernel", "op"), {"shots_count": 5}),
                     ("async", ("kernel", "op"), {})]


def test_target_is_read_at_call_time_and_install_twice_is_harmless():
    guard = load_guard()
    cudaq, calls = fake_cudaq("qpp-cpu")
    guard.install(cudaq)
    first = cudaq.observe
    guard.install(cudaq)
    assert cudaq.observe is first  # not wrapped twice
    cudaq.target = "ibm"
    with pytest.raises(RuntimeError):
        cudaq.observe("kernel", "op")
    cudaq.target = "qpp-cpu"
    assert cudaq.observe("kernel", "op") == "result"
