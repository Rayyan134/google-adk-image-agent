# Cost-Conscious Image Generation Agent (Google ADK)

A production-grade implementation of a cost-aware image generation assistant built using the **Google Agent Development Kit (ADK)** and `gemini-2.5-flash`. 

This project demonstrates how to enforce architectural boundaries and cost guardrails using **Human-in-the-Loop (HITL)** engineering principles to prevent runaway API credits during bulk generation requests.

## 🚀 Key Features

* **Deterministic Input Interceptor:** A Python runtime hook that pre-evaluates user request parameters. If a bulk image request (>1 image) is detected, it triggers an asynchronous pause and requests manual confirmation via standard I/O.
* **Contextual State Routing:** Leverages the ADK's `LlmAgent` and `InMemoryRunner` to safely manage multi-turn session tracking and bind dynamically to Python execution schemas.
* **Sandbox-Compliant Tool Mocking:** Inverts the network-heavy Model Context Protocol (MCP) tool design into a local execution block, ensuring framework parity inside restricted cloud execution environments (like Kaggle or isolated Docker containers).

## 🛠️ Code Structure

The main logic is self-contained within `cost_conscious_agent.py`. It showcases:
1. Environment variable handling for secure API authentication.
2. Structured agent instructions ensuring the model honors manual bypass gates.
3. The framework-standard `async with InMemoryRunner` execution flow.

## 📋 How to Run

1. Clone the repository and install dependencies:
   ```bash
   pip install google-adk