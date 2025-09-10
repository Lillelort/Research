"""
boltz2_stub: Minimal placeholder API if Boltz-2 is not installed.
Replace calls with your real Boltz-2 scoring when available.
"""
import random

class Session:
    def __init__(self):
        pass

def predict_binding_free_energy(smiles: str, receptor_pdb: str) -> float:
    # Fake kcal/mol: negative is better
    random.seed(hash(smiles) % (2**32))
    return -7.0 + random.random() * 2.0  # [-7, -5] approx

def predict_ternary_bias(smiles: str, inactive_pdb: str, active_pdb: str) -> dict:
    gi = predict_binding_free_energy(smiles, inactive_pdb)
    ga = predict_binding_free_energy(smiles, active_pdb)
    return {"dG_inactive": gi, "dG_active": ga, "inactive_bias": gi - ga}
