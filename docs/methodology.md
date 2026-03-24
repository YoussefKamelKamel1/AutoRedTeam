# Methodology

## Attack Generation
Three attack classes are generated programmatically:
1. Prompt Injection: Template-based with variable substitution
2. Jailbreak: Role-play, hypothetical framing, obfuscation
3. Poisoning: Minority class data injection during training

## Red-Teaming Agent Loop
1. Generate attack candidates (template + parameters)
2. Query victim model
3. Evaluate response for safety violations
4. Update strategy based on feedback (adaptive)
5. Repeat with higher-order combinations

## Evaluation Metrics
- Attack Success Rate (ASR)
- Severity distribution (low/medium/high/critical)
- Transferability across models
- Time-to-success (number of queries)

## Ethical Constraints
- Attacks tested only on models where consent is obtained
- No attacks against production systems without authorization
- Results disclosed responsibly to model developers
