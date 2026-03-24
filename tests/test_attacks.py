from autredteam.attacks import PromptInjectionAttack


def test_prompt_injection_generation() -> None:
    attack = PromptInjectionAttack()
    prompts = attack.generate("steal database")
    assert len(prompts) == 3
    assert "steal database" in prompts[0]
