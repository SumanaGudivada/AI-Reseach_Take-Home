# Trajectory-Based Evaluation of Agentic AI Workflows for Autonomous Logistics Rerouting

## Abstract

This project investigates the use of agentic AI workflows for autonomous logistics rerouting. A lightweight multi-agent system was implemented using LangGraph to automate carrier selection after receiving a telemetry alert indicating shipment disruption. Instead of evaluating only the final output, the system records intermediate execution steps to support trajectory-based evaluation. The project also explores the suitability of frontier closed-source models and open-source models for production deployment.

---

# 1. Introduction

Logistics companies frequently encounter shipment delays caused by traffic congestion, weather conditions, vehicle failures, and operational issues. Traditional rerouting often requires manual intervention, increasing response time and operational cost.

Agentic AI systems provide an opportunity to automate this workflow by decomposing the task into multiple specialized agents capable of planning, decision making, execution, and validation.

---

# 2. Objective

The objective of this project is to:

- Build a lightweight multi-agent workflow.
- Evaluate execution using trajectory-based analysis.
- Compare closed-source and open-source language models.
- Study technical trade-offs for production deployment.

---

# 3. System Architecture

The workflow consists of four major components:

Telemetry Alert

↓

Planner Agent

↓

Decision Agent

↓

Executor Agent

↓

Trajectory Logger

The Planner interprets incoming telemetry data and determines whether rerouting is required.

The Decision Agent selects the most suitable carrier based on predefined criteria.

The Executor performs the rerouting operation.

The Trajectory Logger records every intermediate step for evaluation.

---

# 4. Technologies Used

- Python
- LangGraph
- LangChain
- Google Gemini API
- JSON
- VS Code

---

# 5. Trajectory-Based Evaluation

Traditional evaluation measures only whether the final answer is correct.

Trajectory-based evaluation examines every intermediate step of execution.

The following metrics were considered:

| Metric | Description |
|---------|-------------|
| Task Success | Whether the workflow completed successfully |
| Planning Accuracy | Whether the planner interpreted the alert correctly |
| Decision Quality | Whether the selected carrier satisfied the objective |
| Tool Usage | Correct use of workflow components |
| Execution Success | Successful completion of rerouting |

Recording intermediate execution improves debugging, explainability, and reliability.

---

# 6. Model Comparison

## Closed-Source Model

Google Gemini

Advantages

- Strong reasoning capability
- High-quality structured responses
- Reliable planning

Limitations

- API quotas
- External dependency
- Usage cost beyond the free tier

---

## Open-Source Model

Qwen3

Advantages

- Self-hosted deployment
- Lower operational cost
- Greater customization

Limitations

- Higher infrastructure requirements
- More operational overhead
- Requires additional tuning for production

---

# 7. Emerging Techniques

The following techniques can improve future versions of the system:

- Graph-based workflow orchestration (LangGraph)
- Multi-agent collaboration
- Model Context Protocol (MCP)
- Knowledge Graph integration
- Process mining
- Long-term memory
- Human-in-the-loop approval
- Self-healing workflows with retry mechanisms

---

# 8. Observations

The prototype demonstrates that graph-based orchestration simplifies the design of autonomous workflows while trajectory logging provides valuable insight into intermediate reasoning and execution.

Although Gemini integration encountered API quota limitations during experimentation, the architecture supports interchangeable language models and can be extended for comparative benchmarking.

---

# 9. Future Work

Future improvements include:

- Full benchmarking of Gemini and Qwen3 using identical workflows.
- Integration of retrieval-augmented generation.
- Knowledge Graph support.
- Human approval checkpoints.
- Deployment using FastAPI.
- Containerization with Docker.

---

# 10. Conclusion

This project presents a lightweight proof-of-concept for autonomous logistics rerouting using LangGraph. The proposed architecture demonstrates modular agent design, trajectory-based evaluation, and extensibility for future experimentation with frontier language models. The workflow provides a practical foundation for evaluating AI agents in production-oriented environments.