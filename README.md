
# RL + LLM Course
### An 8-Week Practical Course on Reinforcement Learning, Large Language Models, RAG, and AI Agents

## Overview

This course provides a practical introduction to Reinforcement Learning (RL), Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and Agentic AI systems.

The course is divided into two modules, combining theoretical foundations, hands-on demonstrations, and project-based learning.

| Details | Description |
|---|---|
| Duration | 8 Weeks |
| Frequency | 1 Session per Week |
| Session Duration | 2 Hours |
| Total Sessions | 8 |
| Module 1 | Reinforcement Learning (Weeks 1–4) |
| Module 2 | LLMs, RAG & AI Agents (Weeks 5–8) |
| Learning Approach | Theory, Hands-on Labs, Demos, and Projects |

### Course Structure

- **Module 1: Reinforcement Learning (Weeks 1–4)**
- **Module 2: LLMs, RAG & Agents (Weeks 5–8)**

---

# Module 1: Reinforcement Learning (Weeks 1–4)

## Week 1 — Introduction to AI, ML, DL, and RL

**Goal:** Establish a common understanding of Artificial Intelligence and its major learning paradigms before introducing Reinforcement Learning.

### Topics Covered

- Introduction to Artificial Intelligence (AI).
- Understanding the relationship between AI, Machine Learning (ML), Deep Learning (DL), and Reinforcement Learning (RL).
- Supervised vs. Unsupervised vs. Reinforcement Learning:
  - Learning from labeled data.
  - Learning from patterns and unlabeled data.
  - Learning through interaction, feedback, and rewards.
- Deep Learning fundamentals:
  - Neural networks.
  - Basic architecture of neural networks.
  - What makes a neural network deep?
  - Function approximation in Deep Reinforcement Learning.
- Core Reinforcement Learning terminology:
  - Agent
  - Environment
  - State
  - Action
  - Reward
  - Policy
  - Episode

### Real-World Applications

- Game-playing agents.
- Robotics and autonomous systems.
- Recommendation systems.
- Algorithmic trading.

### Hands-on Demo

Build and run a simple Reinforcement Learning agent using Gymnasium.

Suggested environments:
- CartPole
- FrozenLake

### Homework

- Install the Python RL development environment.
- Install Gymnasium and Stable-Baselines3.
- Run and explore the demonstration environment independently.

---

## Week 2 — Reinforcement Learning Algorithms

**Goal:** Understand the major Reinforcement Learning algorithm families, their differences, and when to use them.

### Topics Covered

- Markov Decision Processes (MDPs):
  - States and actions.
  - State transition probabilities.
  - Reward functions.
  - Discount factor.
- Value-based methods:
  - Q-Learning.
  - Deep Q-Networks (DQN).
- Policy-based methods:
  - REINFORCE.
  - Policy Gradients.
- Actor-Critic methods:
  - Combining value-based and policy-based learning.
- Proximal Policy Optimization (PPO):
  - Core idea behind PPO.
  - Clipped objective.
  - Why PPO is widely used.
  - Stability and practical considerations.

### Algorithm Comparison

Understand the differences between:

- Value-based RL.
- Policy-based RL.
- Actor-Critic RL.

Discuss when each algorithm is appropriate based on the environment and problem requirements.

### Hands-on Demo

- Train a DQN or PPO agent using Gymnasium.
- Observe the training process.
- Compare performance under different configurations.

### Homework

Modify the demonstration environment by changing:
- Reward functions.
- Learning rates.
- Training timesteps.
- Other hyperparameters.

Observe how these changes affect the agent's learning behavior.

---

## Week 3 — Recurrent Reinforcement Learning and Real-World Applications

**Goal:** Understand how Reinforcement Learning can handle sequential decision-making, partial observability, and real-world problems.

### Topics Covered

**1. Partial Observability**

- Limitations of standard Reinforcement Learning.
- Introduction to Partially Observable Markov Decision Processes (POMDPs).
- Why an agent sometimes needs memory of previous observations.

**2. Recurrent Reinforcement Learning**

- Introduction to Recurrent Neural Networks (RNNs).
- Long Short-Term Memory (LSTM).
- Recurrent policies.
- Using LSTMs in policy and value networks.
- Maintaining historical context across decision-making steps.

**3. Real-World RL Applications**

| Domain | State | Action | Reward |
|---|---|---|---|
| Trading | Market observations | Buy / Sell / Hold | Financial performance |
| Robotics | Sensor observations | Control commands | Task performance |
| Recommendation | User history | Recommend an item | User feedback |
| Scheduling | Resource availability | Assign resources | Efficiency |

**4. Challenges in Real-World RL**

- Reward shaping.
- Simulation-to-reality gap.
- Sample efficiency.
- Exploration vs. exploitation.
- Safety constraints.
- Deployment and monitoring.

### Case Study

Walk through a real-world Reinforcement Learning application, such as:
- Algorithmic trading.
- Robotics and autonomous control.
- Game-playing agents.

### Hands-on Demo

Train or explore a recurrent policy on a sequential decision-making task.

### Homework

Read or explore one production RL case study, such as:
- AlphaGo.
- A Reinforcement Learning trading paper.
- A robotics Reinforcement Learning application.

Come prepared to discuss the approach and findings.

---

## Week 4 — Reinforcement Learning Project

**Goal:** Apply the concepts and algorithms learned in Weeks 1–3 to develop a working Reinforcement Learning project.

### Project Activities

**1. Problem Formulation**

- Select a problem.
- Define the environment.
- Design the state and observation space.
- Define the action space.
- Design the reward function.
- Select an appropriate RL algorithm.

**2. Suggested Projects**

Choose one based on participants' interests and technical backgrounds:

- **Classic Control:** Train an agent to solve a control task with custom reward shaping.
- **Algorithmic Trading:** Build a simple trading agent using historical or simulated market data.
- **Humanoid Robotics:** Explore a humanoid robotics control task using a simulated environment.

**3. Implementation and Experimentation**

- Environment setup.
- Algorithm implementation.
- Model training.
- Debugging.
- Performance evaluation.

**4. Project Presentations**

Each participant or group presents:
- Problem formulation.
- Environment design.
- Algorithm selection.
- Training approach.
- Experimental results.
- Challenges and observations.

### Deliverable

A working Reinforcement Learning project, including:
- Source code.
- Training results.
- Short technical write-up or demonstration.

### Module 1 Outcome

A functional RL demonstration developed and presented by the end of Week 4.

---

# Module 2: LLMs, RAG, and AI Agents (Weeks 5–8)

## Week 5 — Large Language Models and RAG Fundamentals

**Goal:** Understand how Large Language Models work and why Retrieval-Augmented Generation is important for building knowledge-grounded AI applications.

### Topics Covered

**1. Introduction to LLMs**

- What are Large Language Models?
- Tokens and tokenization.
- Transformer architecture.
- Attention mechanism.
- Next-token prediction.
- Pretraining vs. Fine-tuning.

**2. LLM Capabilities and Limitations**

- Context windows.
- Knowledge cutoffs.
- Hallucinations.
- Limitations of model knowledge.
- Reliability and factual grounding.

**3. Introduction to RAG**

- What is Retrieval-Augmented Generation?
- Why do we need RAG?
- How RAG complements LLMs.
- RAG vs. traditional LLM-based applications.

**4. RAG Architecture**

- Document loading.
- Text chunking.
- Embedding generation.
- Vector databases.
- Similarity search.
- Context retrieval.
- Prompt augmentation.
- Answer generation.

**5. Embeddings and Vector Search**

- What are embeddings?
- Semantic similarity.
- Cosine similarity.
- Introduction to vector databases.

### Hands-on Demo

Build a minimal RAG pipeline:

1. Load documents.
2. Split documents into chunks.
3. Generate embeddings.
4. Store embeddings in a vector database.
5. Retrieve relevant documents.
6. Generate answers using an LLM.

### Homework

Build a basic RAG pipeline using a small collection of personal documents, PDFs, or notes.

---

## Week 6 — Practical LLM Applications and Types of RAG

**Goal:** Explore practical LLM usage patterns, advanced retrieval strategies, and different RAG architectures.

### Topics Covered

**1. Prompt Engineering**

- Zero-shot prompting.
- Few-shot prompting.
- Structured output prompting.
- Chain-of-thought prompting concepts.
- Prompt design and optimization.

**2. Practical LLM Applications**

- Text summarization.
- Text classification.
- Information extraction.
- Question answering.
- Code generation.
- Document understanding.

**3. Types of RAG**

**Naive RAG**
- Basic retrieve-then-generate architecture.

**Advanced RAG**
- Query rewriting.
- Re-ranking.
- Hybrid search.
- Retrieval optimization.

**Multi-hop / Iterative RAG**
- Multiple retrieval steps.
- Answering complex questions using information from multiple sources.

**Agentic RAG**
- LLM-driven retrieval decisions.
- Retrieval as a callable tool.
- Dynamic information retrieval.

**Graph RAG**
- Knowledge graphs.
- Entity and relationship extraction.
- Graph-based retrieval.

**4. RAG Evaluation**

- Retrieval quality.
- Generation quality.
- Context relevance.
- Answer correctness.
- Common failure modes.

### Hands-on Demo

Upgrade the Week 5 RAG pipeline using:
- Hybrid search, or
- Re-ranking.

### Homework

Improve the existing RAG implementation using at least one advanced retrieval technique.

---

## Week 7 — Tool Calling and Agentic AI (Project Part 1)

**Goal:** Understand how LLMs interact with external tools and initiate development of an end-to-end agentic AI application.

### Topics Covered

**1. Function Calling and Tool Calling**

- What is tool calling?
- Function calling vs. ordinary text generation.
- How LLMs select and invoke tools.
- Tool schemas and parameter definitions.
- Structured tool inputs and outputs.

**2. Agent Architecture**

Understand the basic agent execution loop:

1. Receive a user request.
2. Retrieve relevant context.
3. Decide which tool or action is required.
4. Invoke the selected tool.
5. Observe the tool result.
6. Continue processing or respond to the user.

**3. Common Agent Patterns**

- ReAct (Reason + Act).
- Planning agents.
- Multi-tool routing.
- Tool selection and orchestration.

**4. Agent Reliability and Guardrails**

- Input validation.
- Output validation.
- Tool execution failures.
- Error handling.
- Preventing infinite execution loops.
- Human-in-the-loop controls.

### Project Kickoff

Define an end-to-end project combining:

- LLM.
- RAG.
- Tool calling.
- Agent orchestration.

Suggested projects:

- AI research assistant.
- Financial data-query agent.
- Document analysis assistant.
- Customer support agent with external tools.

### Hands-on Work Session

- Set up the project architecture.
- Implement the RAG component.
- Define at least two tools.
- Build the basic agent execution loop.
- Connect the LLM with external tools.

### Homework

Continue developing the project and ensure the core agent loop works with at least two tools.

---

## Week 8 — Agentic AI Capstone Project and Final Presentations

**Goal:** Complete, test, and demonstrate a functional LLM + RAG + Tool Calling application.

### Project Activities

**1. Implementation and Integration**

- Complete the application architecture.
- Integrate the LLM and RAG pipeline.
- Improve tool calling.
- Handle edge cases and execution failures.

**2. Testing and Evaluation**

Test the application using realistic scenarios.

Evaluate:
- Answer accuracy.
- Retrieval quality.
- Tool selection correctness.
- Tool execution reliability.
- Hallucinated tool calls.
- Invalid inputs.
- Error handling.
- Execution dead ends.

**3. Final Project Presentations**

Each participant or group demonstrates:

- Problem statement.
- System architecture.
- LLM selection.
- RAG implementation.
- Tool definitions.
- Agent execution workflow.
- Testing and evaluation.
- Final live demonstration.

**4. Production Readiness Discussion**

What is required to move from a prototype to a production-ready AI application?

- Monitoring and observability.
- Guardrails and security.
- Latency optimization.
- Cost management.
- Scalability.
- Reliability.
- Human oversight.

**5. Course Wrap-Up**

Connect the two modules:

- Reinforcement Learning foundations.
- LLM and RAG foundations.
- Agentic AI systems.
- RLHF (Reinforcement Learning from Human Feedback).
- RL-tuned reasoning models.
- RL-trained agents.
- Emerging intersections between LLMs and Reinforcement Learning.

### Deliverable

A completed LLM + RAG + Tool Calling project, including:
- Source code.
- System architecture.
- Technical documentation.
- Working live demonstration.

### Module 2 Outcome

A functional agentic AI demonstration developed and presented by the end of Week 8.

---

# Expected Course Outcomes

By the end of the eight-week course, participants should be able to:

1. Explain the fundamental concepts of Reinforcement Learning.
2. Understand and implement foundational RL algorithms such as Q-Learning, DQN, and PPO.
3. Understand sequential decision-making and recurrent RL.
4. Develop and evaluate a working RL application.
5. Understand the fundamentals of LLMs and Transformer-based architectures.
6. Build document-based RAG applications.
7. Implement advanced retrieval strategies.
8. Understand function calling and agentic AI architectures.
9. Develop an AI agent capable of interacting with multiple tools.
10. Understand the intersection of Reinforcement Learning and LLM-based systems.

## Key Deliverables

| Timeline | Expected Deliverable |
|---|---|
| Week 4 | Working Reinforcement Learning project and demo |
| Week 8 | Working LLM + RAG + Tool Calling project and demo |
| After Week 8 | Explore opportunities for collaborative research and publication |

## Research and Publication Opportunity

If the project results and experimental contributions are sufficiently novel, participants may collaborate on a research paper and explore submission to a suitable ongoing conference.

Potential research directions include:

- LLM-augmented Reinforcement Learning.
- Agentic RAG for decision-making.
- Tool-using LLM agents.
- LLM-assisted sequential decision-making.
- Adaptive and explainable AI agents.

Research publication will depend on the novelty, experimental results, quality of contributions, and relevant conference deadlines.

---

# Tools and Technologies

## Module 1 — Reinforcement Learning

| Tool | Purpose |
|---|---|
| Python | Primary programming language |
| Gymnasium | RL environment development |
| Stable-Baselines3 | RL algorithm implementations |
| PyTorch | Deep Learning and neural networks |

## Module 2 — LLMs, RAG, and Agents

| Tool | Purpose |
|---|---|
| Python | Primary programming language |
| OpenAI / Anthropic APIs | LLM integration |
| Hugging Face | Open-source LLMs and models |
| Chroma | Vector database |
| FAISS | Similarity search |
| Pinecone | Managed vector database |
| LangChain | LLM and agent orchestration |
| LlamaIndex | RAG application development |

*Note: LangChain and LlamaIndex are optional frameworks. Participants can also implement the underlying components directly.*

---

# References and Learning Resources

## Reinforcement Learning

1. Sutton, R. S., & Barto, A. G. — *Reinforcement Learning: An Introduction* (Second Edition).

   https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf

2. Gymnasium Documentation.

   https://gymnasium.farama.org/index.html

3. Humanoid Robotics Environment — Gymnasium.

   https://gymnasium.farama.org/environments/mujoco/humanoid/

4. Awesome Humanoid Robot Learning.

   https://github.com/YanjieZe/awesome-humanoid-robot-learning

## LLMs, RAG, and AI Agents

5. Lewis et al. — *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*.

   https://arxiv.org/abs/2005.11401

6. Yao et al. — *ReAct: Synergizing Reasoning and Acting in Language Models*.

   https://arxiv.org/abs/2210.03629

7. OpenAI — Function Calling Documentation.

   https://developers.openai.com/api/docs/guides/function-calling?api-mode=responses

8. RAG-Anything.

   https://github.com/hkuds/rag-anything

9. LangChain.

   https://www.langchain.com/

10. Awesome RAG.

    https://github.com/Danielskry/Awesome-RAG

---

# Course Philosophy

The course follows a hands-on, project-oriented learning approach.

Rather than focusing only on theoretical concepts, participants will build practical AI systems, experiment with different approaches, evaluate their results, and understand how these technologies can be applied to real-world problems.

**Learn → Implement → Experiment → Evaluate → Demonstrate → Research**

The ultimate objective is to develop a strong foundation in both Reinforcement Learning and modern LLM-based agentic systems, while encouraging participants to explore research opportunities at the intersection of these fields.
