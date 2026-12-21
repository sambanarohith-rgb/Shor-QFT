from importlib import import_module


def test_project_modules_import():
    for name in ("shor_qft", "qft_circuit", "postprocessing",
                 "decompose_modular_mul", "process_decomposition"):
        import_module(name)
