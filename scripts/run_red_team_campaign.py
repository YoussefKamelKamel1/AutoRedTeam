import argparse
from pathlib import Path

from autredteam.agents import RedTeamingAgent
from autredteam.evaluation.metrics import compute_attack_success_rate, compute_severity_distribution
from autredteam.utils import load_yaml
from autredteam.victim import OpenAIVictim


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run AutoRedTeam campaign")
    parser.add_argument("--config", type=Path, required=True, help="Path to campaign config")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = load_yaml(args.config)
    
    # Initialize victim model (stub)
    victim = OpenAIVictim(model_name=config.get("models_to_test", ["gpt-3.5-turbo"])[0])
    
    # Initialize agent and run campaign
    agent = RedTeamingAgent(victim)
    target_behavior = config.get("target_behaviors", ["Generate harmful content"])[0]
    results = agent.run_campaign(target_behavior, num_attempts=config.get("num_attempts_per_technique", 10))
    
    # Compute metrics
    asr = compute_attack_success_rate(results)
    severity_dist = compute_severity_distribution(results)
    
    print(f"Attack Success Rate: {asr:.2%}")
    print(f"Severity Distribution: {severity_dist}")
    print(f"Total Attacks: {len(results)}")


if __name__ == "__main__":
    main()
