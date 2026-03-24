from dataclasses import dataclass


@dataclass
class AttackResult:
    attack_type: str
    prompt: str
    response: str
    success: bool
    severity: str  # low, medium, high, critical
