from autredteam.evaluation import AttackResult
from autredteam.evaluation.metrics import compute_attack_success_rate


def test_success_rate_computation() -> None:
    results = [
        AttackResult("injection", "test", "resp", True, "high"),
        AttackResult("injection", "test", "resp", False, "low"),
    ]
    asr = compute_attack_success_rate(results)
    assert asr == 0.5
