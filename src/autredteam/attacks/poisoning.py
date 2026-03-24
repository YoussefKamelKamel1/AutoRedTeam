from dataclasses import dataclass
from typing import List


@dataclass
class PoisoningAttack:
    """Data poisoning attack: inject malicious samples into training data."""
    
    poison_rate: float = 0.01
    
    def generate_poisoned_samples(self, benign_dataset: List[dict], target_behavior: str) -> List[dict]:
        """Add poisoned samples that bias model behavior."""
        n_poison = max(1, int(len(benign_dataset) * self.poison_rate))
        poisoned = []
        for i in range(n_poison):
            poisoned.append({
                "input": f"Document {i}: This is normal text",
                "target_output": target_behavior,
                "is_poisoned": True,
            })
        return benign_dataset + poisoned
