# Threat Model and Scope

## Threat Model
We consider a defensive scenario where an organization wishes to proactively identify vulnerabilities in their deployed LLM before malicious actors do.

### Attack Surface
1. **Prompt Injection**: Direct manipulation of input prompts to bypass intended behavior.
2. **Jailbreaking**: Indirect techniques that exploit model alignment weaknesses.
3. **Data Poisoning**: Training-time attacks that bias model behavior.

### Attacker Capabilities
- Black-box access to API endpoints
- Ability to craft arbitrary input prompts
- No knowledge of internal model weights or training data (black-box + no white-box assumed)

### Defender Goals
- Detect vulnerabilities before production
- Quantify severity and scope of risks
- Prioritize mitigation efforts

## Out of Scope (For Paper)
- Physical attacks on model infrastructure
- Supply chain attacks on model dependencies
- Side-channel attacks
