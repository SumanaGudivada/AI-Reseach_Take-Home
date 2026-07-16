# AI Research Take Home Assessment

## Overview

This project demonstrates a lightweight multi-agent AI workflow for autonomous logistics rerouting using LangGraph. The system receives a telemetry alert indicating a shipment disruption, evaluates the situation, selects an alternative carrier, executes the rerouting decision, and records the execution trajectory for evaluation.

The project was developed as a proof-of-concept focusing on agent orchestration, workflow design, and trajectory-based evaluation.

---

# Problem Statement

Modern logistics systems frequently encounter delays caused by weather, vehicle failures, or operational disruptions.

Instead of requiring manual intervention, an AI agent workflow can autonomously:

- detect disruptions
- analyze the situation
- choose an alternate carrier
- execute the rerouting process
- record the complete execution trajectory

---

# Architecture

```

Telemetry Alert

↓

Planner Agent

↓

Decision Agent

↓

Executor Agent

↓

Trajectory Logger

↓

Evaluation

```

---

# Project Structure

```

AI-RESEARCH-ASSIGNMENT/

├── app.py
├── workflow.py
├── planner.py
├── decision.py
├── executor.py
├── trajectory.py
├── llm.py
├── data.json
├── README.md
├── requirements.txt
│
├── evaluation/
│   ├── evaluation.py
│   ├── trajectory.json
│   └── results.csv
│
├── report/
│   └── report.md

```

---

# Technologies Used

- Python
- LangGraph
- LangChain
- Google Gemini API (integration)
- JSON
- VS Code

---

# Agent Workflow

## Planner Agent

Receives telemetry alerts and determines whether rerouting is required.

## Decision Agent

Evaluates available carrier options and selects the most suitable alternative.

## Executor Agent

Executes the rerouting decision.

## Trajectory Logger

Captures every intermediate state of the workflow for later evaluation.

---

# Trajectory-Based Evaluation

Unlike traditional evaluation methods that only assess the final output, this project evaluates the complete execution trajectory.

Metrics considered include:

- Task Completion
- Planning Accuracy
- Tool Usage
- Decision Quality
- Workflow Completion

---

# Future Improvements

- Multi-agent collaboration
- Knowledge Graph integration
- Model Context Protocol (MCP)
- Human-in-the-loop approvals
- Memory-enabled agents
- Open-source model benchmarking (Qwen3)

---

# Setup

Install dependencies

```
pip install -r requirements.txt
```

Run the project

```
python app.py
```

---

# Decision Log

AI coding assistants were used to accelerate development and explore implementation ideas.

Final architectural decisions, LangGraph workflow design, and trajectory evaluation methodology were implemented and refined manually.
