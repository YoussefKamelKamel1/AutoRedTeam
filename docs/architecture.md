# Architecture

## Core Components
1. **Attack Generator**: Template-based + learned attack synthesis
2. **Victim Interface**: Model-agnostic query abstraction
3. **Orchestrator Agent**: Multi-stage campaign execution and adaptation
4. **Evaluator**: Metrics and result aggregation
5. **Reporter**: Results visualization and severity scoring

## Design Principles
- Modularity: Easy to add new attack types or victim models
- Scalability: Batch operations and rate-limiting for API budgets
- Reproducibility: Deterministic seeds and complete logging
- Safety: No hard-coded credentials, environment variable based config
