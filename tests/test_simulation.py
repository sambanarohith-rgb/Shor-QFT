from shor_qft import build_and_run


def test_n15_a7_simulation_recovers_factors():
    result = build_and_run(a=7, N=15, t=8, shots=256, seed_simulator=17)
    assert result["factors"] == (3, 5)
    assert result["period"] == 4
