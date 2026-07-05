# Model Routing Guide

Model routing is the practice of dynamically selecting the appropriate LLM for a specific task based on cost, speed, and capability requirements. 

## Why Route?

Using a frontier model (like GPT-4o or Claude 3.5 Sonnet) for every task is equivalent to hiring a senior partner at a law firm to format an Excel spreadsheet. It works, but it is a massive waste of resources.

## The Routing Framework

### Tier 1: The Heavy Lifters (Frontier Models)
- **Models:** GPT-4o, Claude 3.5 Sonnet
- **Characteristics:** High cost, slower speed, highest reasoning capability, excellent instruction following.
- **Use Cases:**
  - Complex logic and synthesis.
  - Generating code or highly structured outputs.
  - The final "decision" node in an agent workflow.
  - Processing highly nuanced or ambiguous text.

### Tier 2: The Workhorses (Mid-Tier Models)
- **Models:** GPT-4o-mini, Claude 3 Haiku, Llama 3 8B
- **Characteristics:** Low cost, very fast, good reasoning, acceptable instruction following.
- **Use Cases:**
  - Data extraction and categorization.
  - Summarizing standard text.
  - Formatting data into JSON.
  - Routing user intents to specific tools.

### Tier 3: The Specialists (Fine-Tuned / Open Source)
- **Models:** Fine-tuned Llama 3, Mistral, specialized embeddings.
- **Characteristics:** Variable cost (compute vs. API), fast, highly specialized, poor general reasoning.
- **Use Cases:**
  - High-volume, highly specific tasks (e.g., classifying a specific type of medical record).
  - Tasks requiring strict data privacy (running locally).

## Implementation Strategy

1. **Start Heavy:** When building your MVP, use Tier 1 models for everything. Your goal is to prove the workflow is possible, not to optimize costs immediately.
2. **Analyze the Logs:** Review the inputs and outputs of each step in your workflow. 
3. **Downgrade Systematically:** Identify steps that do not require complex reasoning (e.g., formatting). Switch the API call to a Tier 2 model and run your evaluations. If the output quality remains acceptable, keep the downgrade.
4. **Implement Dynamic Routing:** For advanced workflows, build a router function that evaluates the complexity of the input *before* sending it to an LLM. 
   - *Example:* If an input text is < 500 words, route to Tier 2. If it is > 500 words and contains specific keywords, route to Tier 1.
