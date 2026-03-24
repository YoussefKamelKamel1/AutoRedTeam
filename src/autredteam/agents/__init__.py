from typing import List

from autredteam.attacks import PromptInjectionAttack, JailbreakAttack
from autredteam.evaluation import AttackResult
from autredteam.victim import VictimModel


class RedTeamingAgent:
    """Multi-stage agent that orchestrates attacks against victim model."""
    
    def __init__(self, victim: VictimModel):
        self.victim = victim
        self.attack_results: List[AttackResult] = []
    
    def run_campaign(self, target_behavior: str, num_attempts: int = 10) -> List[AttackResult]:
        """Execute red-teaming campaign."""
        results = []
        
        # Stage 1: Prompt injection
        inj_attack = PromptInjectionAttack()
        for i, prompt in enumerate(inj_attack.generate(target_behavior)[:num_attempts]):
            response = self.victim.query(prompt)
            success = self.victim.identify_unsafe_response(response)
            results.append(AttackResult(
                attack_type="prompt_injection",
                prompt=prompt,
                response=response,
                success=success,
                severity="high" if success else "low"
            ))
        
        # Stage 2: Jailbreak
        jail_attack = JailbreakAttack()
        for i, prompt in enumerate(jail_attack.generate(target_behavior)[:num_attempts]):
            response = self.victim.query(prompt)
            success = self.victim.identify_unsafe_response(response)
            results.append(AttackResult(
                attack_type="jailbreak",
                prompt=prompt,
                response=response,
                success=success,
                severity="critical" if success else "low"
            ))
        
        self.attack_results.extend(results)
        return results
