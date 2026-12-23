# SI3003 course plan

This is the plan for the redesigned course: 16 weeks of one 3-hour session, organized as three modules of 4 classes plus 1 evaluation week, with week 16 as a buffer. It describes what each class covers and which materials it uses. Materials are built class by class. **Class 01 is the only finished class**; every other class is pending and may not exist in the repository yet.

## Course at a glance

| Week | Module | Class | Topic | Status |
|---|---|---|---|---|
| 1 | 1 Basics | 01 | Search: A* and adversarial search | Done |
| 2 | 1 Basics | 02 | Optimization: local search to gradient descent | Pending |
| 3 | 1 Basics | 03 | Uncertainty: probability and Markov models | Pending |
| 4 | 1 Basics | 04 | MDPs and reinforcement learning | Pending |
| 5 | 1 Basics | Eval | Module 1 evaluation | Pending |
| 6 | 2 Learning | 06 | How a network learns | Pending |
| 7 | 2 Learning | 07 | Convolutional networks | Pending |
| 8 | 2 Learning | 08 | Pretrained models | Pending |
| 9 | 2 Learning | 09 | Attention and Transformers | Pending |
| 10 | 2 Learning | Eval | Module 2 evaluation | Pending |
| 11 | 3 Modern | 11 | Large language models | Pending |
| 12 | 3 Modern | 12 | Retrieval-augmented generation (RAG) | Pending |
| 13 | 3 Modern | 13 | Agents | Pending |
| 14 | 3 Modern | 14 | Evaluating LLM systems (evals) | Pending |
| 15 | 3 Modern | Eval | Module 3 evaluation: final project | Pending |
| 16 | Buffer | — | Makeup class or catch-up | — |

**The thread across modules.** Module 1 builds agents that search and optimize, then act under uncertainty and learn from reward. Module 2 learns functions from data with neural networks. Module 3 puts learned models back inside agents: LLM agents with tools.

### How every class works

- **Slides** in Quarto (Reveal.js), one `slides/claseNN.qmd` per class, built mostly from existing figures.
- **2–3 short Manim animations** per class, embedded in the deck.
- **One interactive notebook** finished in class (Colab-ready, in Spanish).
- **3 small exercises** as the only homework, in the style of deep-ml: one function each, a fixed signature, a worked example and public tests in the notebook. Grading uses additional tests.
- **Core and cuttable blocks.** Each class marks blocks that can be dropped on the day if time runs short. Dropped blocks become optional reading, and the module evaluation covers only the core.
- English technical terms stay next to the Spanish ones (for example, *tasa de aprendizaje, learning rate*), since the libraries use them.

---

## Module 1 — Basics (weeks 1–5)

Module 1 follows the first lectures of [Harvard CS50 AI](https://cs50.harvard.edu/ai/) (Search, Uncertainty, Optimization, Learning), without Knowledge/logic, and with Optimization before Uncertainty so that probability leads straight into MDPs and RL. Students already know data structures and algorithms, so BFS and DFS are a fast review.

| Class | Topic | CS50 AI lecture | Sets up later |
|---|---|---|---|
| 01 | Search: A*, minimax, alpha-beta (MCTS optional) | 0 Search | Agents that plan; tree search over LLM reasoning (Module 3) |
| 02 | Optimization: local search to gradient descent | 3 Optimization (no CSP) | Training neural networks (Module 2) |
| 03 | Probability, Bayes' rule, Markov chains, expected utility | 2 Uncertainty | MDPs (Class 04); language models as probability (Module 3) |
| 04 | MDPs and Q-learning | 4 Learning, RL part only | DQN and AlphaZero (Module 2); RLHF (Module 3) |

### Class 01 — Search: A* and adversarial search (week 1)

By the end of class, students can formulate a problem as a search problem, explain BFS, DFS and UCS as one algorithm with different frontiers, design an admissible heuristic and argue why A* is optimal with it, and build a game player with minimax and alpha-beta pruning.

| Time | Block | Content |
|---|---|---|
| 0:00–0:10 | Welcome | Course map and rules. "What is AI" and rational agents are pre-class reading |
| 0:10–0:40 | Search problems | State-space formulation (Romania, Pac-Man state size); generic graph search; stack, queue and priority queue give DFS, BFS, UCS |
| 0:40–1:25 | Informed search | Heuristics, greedy best-first, A*, admissibility; consistency in one slide |
| 1:25–1:35 | Break | |
| 1:35–2:20 | Adversarial search | Games as search; minimax; alpha-beta on a worked tree; depth limit and evaluation functions |
| 2:20–3:00 | Lab | Tic-tac-toe with minimax and alpha-beta |

- **Lab goal:** the player never loses to a random or a perfect opponent, and the notebook reports nodes expanded with and without pruning.
- **Animations:** BFS, UCS and A* racing on the same grid; minimax values backing up a tree; alpha-beta pruning the same tree.
- **Exercises:** `astar`, `es_admisible`, `alfabeta`.
- **Optional, outside class time:** Monte Carlo tree search (UCB1, rollouts, AlphaGo) with an optional Connect Four notebook.
- **Reading:** Russell & Norvig 4th ed., ch. 1–2 (before class), 3.1–3.5 and 5.1–5.3; CS50 AI Lecture 0.
- **Cuttable:** depth limits and evaluation functions; the Pac-Man state-size example.

### Class 02 — Optimization: from local search to gradient descent (week 2)

By the end of class, students can tell a path-search problem from an optimization problem, implement hill climbing with random restarts and simulated annealing, describe the genetic algorithm loop, and derive and implement gradient descent for mean squared error, including diagnosing a bad learning rate.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | From paths to best states | Objective functions, the state-space landscape, houses and hospitals |
| 0:15–0:50 | Hill climbing | Steepest ascent, local optima, plateaus, ridges, random restarts; 8-queens |
| 0:50–1:15 | Simulated annealing | Accepting worse moves with probability exp(−Δ/T); cooling schedules; local beam search |
| 1:15–1:30 | Genetic algorithms | The loop in one worked example |
| 1:30–1:40 | Break | |
| 1:40–2:20 | Gradient descent | MSE for fitting a line, the gradient, the update rule, learning rate too small or too large, SGD and mini-batches |
| 2:20–3:00 | Lab | Hospitals with hill climbing vs. annealing; gradient descent from scratch in NumPy |

- **Lab goals:** annealing's mean cost over 20 runs beats hill climbing's; gradient descent coefficients match the closed-form solution within 1e-3, with loss curves for three learning rates, one of which diverges.
- **Reading:** Russell & Norvig ch. 4.1–4.2 and 19.6; CS50 AI Lecture 3 (local search).
- **Cuttable:** genetic algorithms; local beam search; SGD and mini-batches (Module 2 covers them again).

### Class 03 — Uncertainty: probability and Markov models (week 3)

By the end of class, students can compute marginals and conditionals from a joint distribution, apply Bayes' rule (including the base-rate trap), simulate a Markov chain and find its stationary distribution, and choose an action by maximum expected utility.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | Why uncertainty | Partial observation and random outcomes |
| 0:15–1:05 | Probability | Random variables, joint, marginalization, conditional, product rule, independence, Bayes' rule; the medical-test example |
| 1:05–1:15 | Break | |
| 1:15–1:45 | Markov chains | Transition matrix, sampling, stationary distribution; a word chain as a first language model |
| 1:45–2:05 | Expected utility | Utilities, maximum expected utility, the step to MDPs |
| 2:05–3:00 | Lab | Bayes' rule by Monte Carlo; stationary distribution by simulation and power iteration; a word-level Markov chain on a public-domain Spanish text |

- **Optional, outside class time:** Bayesian networks and rejection sampling (Russell & Norvig 13.1–13.2, CS50 AI Lecture 2).
- **Reading:** Russell & Norvig ch. 12, 14.1 and 16.1; CS50 AI Lecture 2.
- **Cuttable:** Markov text generation; the page-ranking homework.

### Class 04 — MDPs and reinforcement learning (week 4)

By the end of class, students can specify an MDP, write the Bellman optimality equation and solve a Gridworld with value iteration, implement tabular Q-learning with ε-greedy exploration, and explain why large state spaces need a neural Q-function.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | From one decision to many | Expected utility over time, Gridworld, the parts of an MDP |
| 0:15–0:50 | Value iteration | Policies, returns, discount, Bellman equation, value iteration worked by hand |
| 0:50–1:00 | No model? | What changes when transitions and rewards are unknown |
| 1:00–1:10 | Break | |
| 1:10–2:00 | Q-learning | Agent–environment loop, Q-values, the temporal-difference update, ε-greedy and decay |
| 2:00–2:15 | Bridge to Modules 2 and 3 | DQN, AlphaZero, RLHF as RL on language models |
| 2:15–3:00 | Lab | Value iteration on Gridworld; Q-learning on slippery FrozenLake 4x4 |

- **Lab goal:** at least 70% success over 1,000 FrozenLake evaluation episodes.
- **Homework:** a Q-learning exercise set and Taxi (mean reward of at least 7 over 100 episodes).
- **Reading:** Russell & Norvig ch. 17.1–17.2 and 22.1–22.3; Sutton & Barto ch. 3 and 6.5; CS50 AI Lecture 4 (RL part).
- **Cuttable:** shorter bridge slides; the Taxi homework.

### Module 1 evaluation (week 5)

Two parts: a written part by hand (search, games, local search, gradient descent, probability and Q-learning) and a practical part in code (a tabular Q-learning agent in a Pacman environment). If the semester loses a session, Classes 03 and 04 merge and Markov chains are dropped.

**Not covered in Module 1:** classical machine learning, constraint satisfaction, linear programming, policy iteration, and propositional and first-order logic.

---

## Module 2 — Learning (weeks 6–10)

Module 2 follows NVIDIA's [Fundamentals of Deep Learning](https://github.com/NVDLI/fundamentals-of-deep-learning): its six parts become four classes, in **PyTorch**. One example runs through Classes 06–08: reading the American Sign Language (ASL) alphabet. Students try a dense network, then a CNN, then a CNN with augmentation, and finally use it on new photos. Class 09 adds the attention material that Module 3 relies on.

| Week | Class | NVIDIA parts | What we add |
|---|---|---|---|
| 6 | How a network learns | 1 and 2 | Backpropagation by hand |
| 7 | Convolutional networks | 3 and first half of 4 | Output size and parameter count |
| 8 | Pretrained models | Second half of 4, and 5 | Residual connections |
| 9 | Attention and Transformers | 6 | Full attention, causal mask, Transformer block |
| 10 | Evaluation | — | Written part and practical |

### Class 06 — How a network learns (week 6)

By the end, students can train a classifier in PyTorch, explain each line of the training loop, and recognize overfitting from the curves.

| Time | Block | Content |
|---|---|---|
| 0:00–0:20 | Learning from data | Rules vs. examples, when deep learning is worth it, data and labels |
| 0:20–0:55 | From a line to a network | Gradient descent recalled from Class 02, the neuron, layers, why activations are needed |
| 0:55–1:20 | Backpropagation | Chain rule by hand on a tiny network, then the same gradients from PyTorch |
| 1:20–1:30 | Break | |
| 1:30–1:50 | Classification | Logits, softmax, cross-entropy |
| 1:50–2:30 | Lab 1 | MNIST: data, model, loss, training loop |
| 2:30–2:40 | Overfitting | Training vs. validation |
| 2:40–3:00 | Lab 2 (cuttable) | Dense network on ASL, which overfits |

- **Exercises:** forward pass of a two-layer network; softmax with cross-entropy; one gradient step for a neuron.
- **Animations:** a point descending the loss surface while its line fits the data; gradients flowing back through a small graph.

### Class 07 — Convolutional networks (week 7)

By the end, students can compute the output size and parameters of a convolution, build a CNN, and choose augmentations that keep the label true.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | What flattening loses | The dense ASL result and why pixels need their neighbors |
| 0:15–0:55 | Convolution | Kernels, a worked example, stride, padding, output-size formula |
| 0:55–1:20 | The CNN | Learned kernels, channels, edges to objects, pooling, dropout (batch normalization in detail is cuttable) |
| 1:20–1:30 | Break | |
| 1:30–2:05 | Lab 1 | CNN on ASL, compared with the dense network |
| 2:05–2:25 | Data augmentation | Flips, rotation, crops, brightness; when each one breaks the label |
| 2:25–3:00 | Lab 2 | Train with augmentation, compare the three models, save the best |

- **Exercises:** 2D convolution in NumPy; output size and parameter count; max pooling.
- **Animations:** a kernel sliding over an image; the same kernel with different stride and padding.

### Class 08 — Pretrained models (week 8)

By the end, students can use a trained model on new images, adapt a pretrained one to a small dataset, and say when to freeze or fine-tune.

| Time | Block | Content |
|---|---|---|
| 0:00–0:20 | Using a model | Same preprocessing as in training: size, channels, batch |
| 0:20–0:45 | Lab 1 | The ASL model on new photos, including the students' own |
| 0:45–1:15 | Pretrained models | ImageNet, VGG16, and residual connections |
| 1:15–1:25 | Break | |
| 1:25–1:45 | Lab 2 (cuttable) | A dog door with VGG16 as it is |
| 1:45–2:10 | Transfer learning | New head, freezing, fine-tuning with a small learning rate, inherited bias |
| 2:10–3:00 | Lab 3 | A door that opens only for one specific dog |

- **Exercises:** turn an image into a valid batch; count trainable parameters after freezing; turn a logit into a decision with a threshold.
- **Animations:** the old head removed and a new one attached; which weights move when frozen and when fine-tuning.

### Class 09 — Attention and Transformers (week 9)

By the end, students can compute attention by hand and in PyTorch, explain the causal mask, and draw a Transformer block. Class 11 reviews these ideas for only 10 minutes, so all three are core.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | Words as vectors | Tokens, one-hot, embeddings, in brief |
| 0:15–1:05 | Attention | Query, key and value; scores, scaling, softmax, weighted sum; a three-word example by hand |
| 1:05–1:20 | Causal mask | Why a model that writes text cannot look ahead |
| 1:20–1:30 | Break | |
| 1:30–2:05 | Transformer block | Several heads, positions, residuals, normalization, MLP; BERT vs. GPT |
| 2:05–2:45 | Lab 1 | Write attention from scratch, check it against PyTorch, plot who attends to whom |
| 2:45–3:00 | Lab 2 (cuttable) | BERT fills in a missing word |

- **Lab goal:** the output matches `torch.nn.functional.scaled_dot_product_attention` within 1e-5, with and without the mask.
- **Exercises:** scaled dot-product attention; causal mask; split a tensor into heads.
- **Animations:** one word's query meeting every key and mixing the values; the mask hiding future words.
- **Left out of NVIDIA part 6:** autoencoders, diffusion, reinforcement learning (already in Class 04) and NVIDIA's containers.

### Module 2 evaluation (week 10)

Two parts, as in Module 1: a written part by hand (backpropagation, cross-entropy, CNN sizes, training curves, attention) and a practical part in code (adapting a pretrained model to a small image set not seen in class).

**Not covered in Module 2:** object detection (YOLO) and segmentation.

---

## Module 3 — Modern (weeks 11–15)

Module 3 builds on the 2026-2 classes on LLMs, RAG and agents, and adds selected material from Haggai Roitman's [Agentic AI course](https://haggair.github.io/agentic-ai-course/). Class 14 (evals) draws most on that series. One example runs through all four classes: a company-documents assistant. Students chat with a bare model in Class 11, ground it in documents in Class 12, give it tools in Class 13 and measure it in Class 14. The exercises need no API key.

| Week | Class | Main source in the series | Also uses |
|---|---|---|---|
| 11 | LLMs | L01 LLM Architecture | L04 RL for language models |
| 12 | RAG | L18 Retrieval-Augmented Generation | — |
| 13 | Agents | L24 Agent Design Patterns | L17 Introduction to Agentic AI, L26 MCP |
| 14 | Evals | L16 LLM Evaluation | L25 Benchmarks, L18 |

### Class 11 — LLMs (week 11)

By the end, students can explain how a model turns text into a next-token distribution, control how it samples, and describe how a text predictor becomes an assistant.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | Text as prediction | Next-token loop, starting from the Markov chains of Class 03 |
| 0:15–0:45 | Tokens and embeddings | Tokenizer, one byte-pair merge by hand, embedding space |
| 0:45–0:55 | Attention review | Causal attention and the Transformer block, as taught in Module 2 |
| 0:55–1:25 | Decoding | Greedy, temperature, top-k, top-p; why models hallucinate |
| 1:25–1:35 | Break | |
| 1:35–2:00 | From predictor to assistant | Pretraining, instruction tuning, chat templates, RLHF as the MDP of Class 04 (training on verifiable rewards is cuttable) |
| 2:00–3:00 | Lab | Chat with the bare model about the company documents, watch it invent facts, then fix format with prompts and structured output |

- **Exercises:** softmax with temperature; top-p filter; one byte-pair merge step.
- **Animations:** the next-token loop; a distribution changing with temperature.

### Class 12 — RAG (week 12)

By the end, students can build a RAG pipeline, choose chunking and search settings, and tell a retrieval failure from a generation failure.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | Why retrieval | RAG vs. fine-tuning vs. long context |
| 0:15–0:50 | Embeddings | Sentence embeddings, Sentence-BERT, cosine similarity |
| 0:50–1:15 | Chunking and pipeline | Chunk size and overlap, grounded prompt with sources |
| 1:15–1:25 | Break | |
| 1:25–1:50 | Search | BM25 and vector search, fused by rank; approximate search as an idea (how HNSW works is cuttable) |
| 1:50–2:10 | Better retrieval | Re-ranking, recall@k and MRR, where RAG fails (agentic RAG is cuttable) |
| 2:10–3:00 | Lab | The company assistant with documents |

- **Exercises:** chunking with overlap; top-k by cosine similarity; reciprocal rank fusion.
- **Animations:** a query finding its nearest chunks; two rankings fused into one.

### Class 13 — Agents (week 13)

By the end, students can write an agent loop from scratch, define tools, decide when a fixed workflow is enough, and limit what an agent can do.

| Time | Block | Content |
|---|---|---|
| 0:00–0:20 | From LLM to agent | The agent of Class 01 with an LLM as its policy; workflow vs. agent |
| 0:20–0:55 | The loop | Loop in Python, message history as state, growing cost, context budget |
| 0:55–1:20 | Tools | Life of a tool call, function calling, MCP in one slide |
| 1:20–1:30 | Break | |
| 1:30–1:55 | Reasoning | Chain-of-thought and ReAct (Tree-of-Thoughts, which links back to Class 01, is cuttable) |
| 1:55–2:20 | Patterns and safety | Five workflow patterns; stopping a stuck loop; prompt injection through a tool result |
| 2:20–3:00 | Lab | Give the company assistant tools, then add a tool-call budget (the same loop in LangGraph is cuttable) |

- **Exercises** (with a scripted fake model): validate and run a tool call; agent loop with a step limit; trim the history to a token budget.
- **Animations:** the agent loop filling the message history; an injected instruction hijacking a tool result.

### Class 14 — Evals (week 14)

By the end, students can build a small test set, combine code checks with an LLM judge, and say whether version B is really better than version A.

| Time | Block | Content |
|---|---|---|
| 0:00–0:15 | Why it is hard | Many valid answers, several quality dimensions; choosing a method |
| 0:15–0:45 | Test sets and RAG metrics | Writing cases; code checks first; retrieval metrics vs. faithfulness and relevancy |
| 0:45–1:15 | LLM as judge | Pointwise and pairwise prompts, position bias, panels, checking the judge against people (Cohen's kappa is cuttable) |
| 1:15–1:25 | Break | |
| 1:25–1:50 | Evaluating agents | Task success, tool-use accuracy, efficiency; why one run is not enough |
| 1:50–2:10 | How sure are we? | Confidence interval for a pass rate; release checklist (contamination and Goodhart's law are cuttable) |
| 2:10–3:00 | Lab | Compare two versions of the assistant on 20 questions, with code checks, a judge and intervals |

- **Exercises:** recall@k and MRR; Wilson interval; a pairwise verdict that survives swapping the order.
- **Animations:** the interval shrinking as cases are added; a judge changing its verdict when the answers swap places.

### Module 3 evaluation (week 15)

The [final project](../proyecto/README.md): a RAG system or an agent with tools, presented in class. Its test cases are scored with the Class 14 method, at least with code checks; the LLM judge is optional.

**Not covered in Module 3:** agent memory, agent-to-agent protocols and agent frameworks beyond an optional LangGraph example.

---

## Credits and license

The course is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

- **Module 2** adapts NVIDIA's [Fundamentals of Deep Learning](https://github.com/NVDLI/fundamentals-of-deep-learning). Its text and figures are CC BY 4.0 and its code is Apache 2.0; each adapted deck and notebook credits NVIDIA, links the license and notes the changes. NVIDIA's name and logo are not licensed and are not reused.
- **Module 3** adapts "Agentic AI: From First Principles to Production" lecture slides by Haggai Roitman, based on *The Hitchhiker's Guide to Agentic AI*, CC BY-SA 4.0, adapted and translated.
- Third-party figures that cannot be relicensed are redrawn or marked as excluded from the license.
