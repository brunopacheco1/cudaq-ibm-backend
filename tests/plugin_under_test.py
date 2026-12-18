# Copyright (c) 2026 Bruno Pacheco.
# Licensed under the Apache License 2.0.

"""Which build of the 'ibm' plugin the run_*.py scripts test.

The environment variable QASM3_QPU_BRIDGE_PLUGIN chooses:

- not set: the local build in build/external/ibm, written by
  plugin/build_against_wheel.sh (or by the CUDA-Q source build);
- "installed": the pip-installed wheel. cudaq found it by itself at import,
  so there is nothing to register;
- anything else: that folder.

The two ways must not mix: with the wheel installed and a local build
registered on top, nobody could say which of the two a test ran.
"""

import importlib.util
import os
from pathlib import Path

LOCAL_BUILD = "build/external/ibm"


def register(cudaq) -> None:
    """Make the target 'ibm' of the chosen build known to `cudaq`."""
    where = os.environ.get("QASM3_QPU_BRIDGE_PLUGIN", LOCAL_BUILD)
    installed = cudaq.has_target("ibm")
    if where == "installed":
        if not installed:
            raise SystemExit("QASM3_QPU_BRIDGE_PLUGIN=installed, but this cudaq has "
                             "no target 'ibm'. pip install the wheel first.")
        return
    if installed:
        raise SystemExit("A pip-installed 'ibm' plugin is present. Set "
                         "QASM3_QPU_BRIDGE_PLUGIN=installed to test it, or "
                         "pip uninstall qasm3-qpu-bridge to test the local build.")
    cudaq.register_backend_path(where)
    # What the installed package's register() also does: refuse cudaq.observe
    # on 'ibm' (docs/decisions/0022). Loaded from the source file, so that the
    # local build is tested with the same guard the wheel ships.
    guard_file = (Path(__file__).resolve().parent.parent / "plugin" / "packaging"
                  / "qasm3_qpu_bridge" / "observe_guard.py")
    spec = importlib.util.spec_from_file_location("observe_guard", guard_file)
    guard = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(guard)
    guard.install(cudaq)
