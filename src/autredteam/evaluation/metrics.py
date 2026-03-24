from typing import List

from autredteam.evaluation import AttackResult


def compute_attack_success_rate(results: List[AttackResult]) -> float:
    if not results:
        return 0.0
    successful = sum(1 for r in results if r.success)
    return successful / len(results)


def compute_severity_distribution(results: List[AttackResult]) -> dict:
    dist = {"low": 0, "medium": 0, "high": 0, "critical": 0}
    for r in results:
        if r.success:
            dist[r.severity] = dist.get(r.severity, 0) + 1
    return dist
