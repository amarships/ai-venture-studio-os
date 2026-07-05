# Human-in-the-Loop (HITL) Patterns

Integrating human oversight is crucial for the reliability and safety of AI agents, especially in high-stakes domains. This document outlines common HITL patterns.

## 1. The "Review and Approve" Pattern (Gatekeeper)

This is the most common pattern. The agent performs the work but cannot finalize the action without human sign-off.

**How it works:**
1. The agent processes data and generates a proposed output (e.g., a drafted email, a categorized expense report).
2. The output is placed in a queue or sent via notification (e.g., Slack, email) to a human reviewer.
3. The human reviews the output, makes any necessary edits, and clicks "Approve."
4. The system executes the final action.

**Best For:** Outbound communications, financial transactions, legal document generation.

## 2. The "Exception Handling" Pattern (Escalation)

The agent operates autonomously for the majority of tasks but escalates to a human when it encounters an edge case or its confidence score is low.

**How it works:**
1. The agent evaluates the input data.
2. If the data fits known patterns and the agent's confidence score is above a predefined threshold (e.g., 95%), it processes the task autonomously.
3. If the confidence score is below the threshold, or if an error occurs, the task is routed to a human exception queue.

**Best For:** High-volume data entry, customer support triage, standard document processing.

## 3. The "Human as a Tool" Pattern (Oracle)

In this pattern, the agent treats the human as an external tool or API it can query when it lacks information.

**How it works:**
1. The agent begins processing a complex task.
2. It encounters a missing piece of context or a subjective decision it cannot make.
3. The agent pauses execution and sends a specific question to the human (e.g., "Does this clause override the standard NDA?").
4. The human provides the answer, and the agent resumes execution.

**Best For:** Complex research, strategic planning, nuanced decision-making workflows.

## 4. The "Post-Execution Audit" Pattern (Reviewer)

The agent operates fully autonomously, but a human reviews a sample of its outputs after the fact to monitor performance and identify areas for improvement.

**How it works:**
1. The agent processes tasks and executes actions autonomously.
2. A random sample (e.g., 5%) of the agent's outputs is flagged for review.
3. A human audits the sampled outputs, scores the agent's performance, and provides feedback that is used to refine the agent's prompts or fine-tune the model.

**Best For:** Low-risk, high-volume tasks where occasional errors are acceptable but continuous improvement is desired.
