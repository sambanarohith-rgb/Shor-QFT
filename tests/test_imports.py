import sys, importlib
from pathlib import Path
project_root=Path(__file__).resolve().parents[1]
src_dir=project_root/'src'
sys.path.insert(0,str(src_dir))
modules=['shor_qft','qft_circuit','postprocessing','decompose_modular_mul','process_decomposition']
for m in modules:
    importlib.import_module(m)
