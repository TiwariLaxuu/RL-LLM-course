# RL-LLM-course


RL+LLM Course — 8-Week Schedule
Overview
Format: 1 session/week, 2 hours each
Module 1: Reinforcement Learning — Weeks 1–4
Module 2: LLMs, RAG & Agents — Weeks 5–8
Module 1 — Reinforcement Learning
Week 1 — Intro to AI, ML, DL, RL
Goal: Give everyone shared footing before diving into RL specifics.
What is AI? Where ML, DL, and RL fit relative to each other
Supervised vs. unsupervised vs. reinforcement learning — learning from labels vs. learning from feedback/reward
Quick DL refresher: neural networks, what "deep" adds to RL later (function approximation)
Core RL vocabulary: agent, environment, state, action, reward, policy, episode
Real-world RL examples (game-playing agents, robotics, recommendation systems, trading bots)
Demo: a simple agent in a toy environment (Gymnasium — CartPole or FrozenLake)
Homework: Install Python RL stack (gymnasium, stable-baselines3); run the demo environment yourself.
Week 2 — RL Algorithms
Goal: Cover the core algorithm families so students know what tool fits what problem.
Markov Decision Processes formalized: states, transitions, reward function, discount factor
Value-based methods: Q-learning, Deep Q-Networks (DQN)
Policy-based methods: REINFORCE, policy gradients
Actor-Critic methods (bridging value + policy)
PPO (Proximal Policy Optimization) — the modern default, why it's stable and widely used
Comparison table: when to use value-based vs. policy-based vs. actor-critic
Demo: train DQN or PPO on a simple Gym environment, compare results
Homework: Modify the demo environment's reward function or hyperparameters and observe the effect on training.
Week 3 — Recurrent RL / Real-World Applications
Goal: Move from toy environments to how RL is applied when state isn't fully observable or fixed-size.
Why standard RL struggles with partial observability and sequences (POMDPs)
Recurrent policies: using RNNs/LSTMs in the policy/value network to carry memory across steps
Real-world application domains and their RL framing:
Trading/finance (state = market data, action = buy/sell/hold, reward = P&L)
Robotics/control
Recommendation systems (state = user history, action = recommendation, reward = engagement)
Resource allocation / scheduling
Challenges in real deployments: reward shaping, simulation-to-real gap, sample efficiency, safety constraints
Case study walkthrough (e.g., a trading agent or robotics)
Demo: a recurrent policy on a sequential decision task, or a real-world RL case study walkthrough
Homework: Read/watch a case study on a production RL system (e.g., AlphaGo, a trading RL paper, or a robotics case study) — come ready to discuss.
Week 4 — Project on RL
Goal: Apply everything from Weeks 1–3 to a hands-on project.
Project framing session: pick a problem, define state/action/reward space
Suggested project options (pick one based on group interest/skill level):
Train an agent to solve a classic control task with a twist (custom reward shaping)
Build a simple trading RL agent on historical/simulated data
Build a robotics agent how to play (humanoid robotics) 
Work session: implement, train, debug (instructor circulates/assists)
Short presentations: each participant/group shows their environment setup, approach, and results
Wrap-up: common pitfalls seen across projects, what "production-ready RL" would add on top
Deliverable: Working RL project (code + short results writeup/demo).
Module 2 — LLMs, RAG & Agents
Week 5 — LLMs and RAG
Goal: Build foundational understanding of how LLMs work and why RAG exists.
How LLMs work (high level): tokens, transformers, next-token prediction, pretraining vs. fine-tuning
Capabilities and limitations: hallucination, knowledge cutoff, context window limits
What is RAG (Retrieval-Augmented Generation) and why it solves the "outdated/missing knowledge" problem
RAG architecture: embedding, vector store, retrieval, augmented prompt, generation
Embeddings and similarity search (cosine similarity, vector databases overview)
Demo: build a minimal RAG pipeline (load docs → embed → store in vector DB → retrieve → generate answer)
Homework: Build a basic RAG pipeline over your own small document set (e.g., a PDF or set of notes).
Week 6 — Use of LLMs, Types of RAG
Goal: Go deeper into practical LLM usage patterns and RAG variants.
Prompt engineering essentials: zero-shot, few-shot, chain-of-thought, structured output prompting
Practical LLM usage patterns: summarization, classification, extraction, Q&A, code generation
Types of RAG:
Naive RAG (basic retrieve-then-generate)
Advanced RAG: query rewriting, re-ranking, hybrid search (keyword + semantic)
Multi-hop / iterative RAG
Agentic RAG (retrieval as a tool the model calls, rather than a fixed pipeline step)
Graph RAG (knowledge-graph-based retrieval) — brief overview
Evaluating RAG systems: retrieval quality vs. generation quality, common failure modes
Demo: upgrade last week's RAG pipeline with re-ranking or hybrid search
Homework: Improve your RAG pipeline from Week 5 using one advanced technique covered this week.
Week 7 — Tool Calling — Full Project (Part 1)
Goal: Learn tool/function calling and start building an agentic system end-to-end.
What is tool calling / function calling in LLMs — how it works under the hood
Designing good tool schemas (clear names, descriptions, parameters)
Agent loop: retrieve context → decide → call tool → observe result → respond/iterate
Common agent patterns: ReAct (reason+act), planning agents, multi-tool routing
Guardrails: validating tool inputs/outputs, handling tool failures, avoiding infinite loops
Project kickoff: define a full project combining LLM + RAG + tool calling (e.g., a research assistant, a data-query agent, a customer-support agent with tools for lookup/actions)
Work session: scaffold the project — set up tools, RAG component, and basic agent loop
Homework: Continue building your project; have the core agent loop working with at least 2 tools by next session.
Week 8 — Project (Final)
Goal: Complete and present the capstone project from Week 7.
Work session: finish implementation, polish tool calling, handle edge cases/failure modes
Testing: run through realistic scenarios, check for hallucinated tool calls, bad inputs, dead ends
Final presentations: each participant/group demos their project (LLM + RAG + tool calling system)
Group discussion: what would it take to make this production-ready (monitoring, guardrails, latency, cost)?
Course wrap-up: recap Module 1 → Module 2 arc (RL foundations → LLM/agent foundations), resources for continued learning, how RL and LLMs increasingly intersect (RLHF, RL-tuned reasoning models, RL-trained agents) as a bridge to further study
Deliverable: Completed LLM + RAG + tool-calling project (code + live demo). 

Expected Outcomes: 
RL Demo on 4th week and LLM+RAG demo on 8th week. 
If possible we will write a paper and submit to the ongoing conference as well. 

Tools by Module

Module 1 (RL): Python, Gymnasium, Stable-Baselines3, PyTorch
Module 2 (LLM): Python, an LLM API (OpenAI/Anthropic/open-source via Hugging Face), a vector DB (e.g., Chroma, FAISS, or Pinecone), LangChain or LlamaIndex (optional, for RAG scaffolding), function/tool-calling support from the chosen LLM provider

References
Sutton & Barto, Reinforcement Learning: An Introduction : https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf 
OpenAI Gymnasium documentation : https://gymnasium.farama.org/index.html 
Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (original RAG paper) : https://arxiv.org/abs/2005.11401 
Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models : https://arxiv.org/abs/2210.03629 
Anthropic / OpenAI tool-use / function-calling documentation : https://developers.openai.com/api/docs/guides/function-calling?api-mode=responses 
RAG-Anything : https://github.com/hkuds/rag-anything 
Langchain : https://www.langchain.com/ 
Awesome-RAG : https://github.com/Danielskry/Awesome-RAG 
Awesome-humanoid-robot-learning : https://github.com/YanjieZe/awesome-humanoid-robot-learning 
Gym documentation humanoid : https://gymnasium.farama.org/environments/mujoco/humanoid/ 
