# Caching Playbook

Caching is the easiest way to drastically reduce LLM costs and improve response times. If you ask an LLM the exact same question twice, you should only pay for it once.

## 1. Exact Match Caching

This is the simplest form of caching. 

**How it works:**
1. Before sending a prompt to the LLM, hash the exact text of the prompt.
2. Check your database (e.g., Redis, Postgres) to see if that hash exists.
3. If it exists, return the stored response immediately. Cost = $0. Time = ~50ms.
4. If it does not exist, call the LLM, store the hash and the response, and return it to the user.

**Best For:**
- Automated background workflows where the input data is often identical (e.g., re-processing the same daily report).
- System prompts or few-shot examples that are sent with every request.

## 2. Semantic Caching

Exact match caching fails if the user changes a single comma in the prompt. Semantic caching solves this by comparing the *meaning* of the prompts.

**How it works:**
1. Convert the incoming user prompt into a vector embedding.
2. Query a vector database (e.g., Pinecone, Milvus) for similar embeddings.
3. If a previous prompt has a similarity score above a strict threshold (e.g., 0.98), return the cached response.

**Best For:**
- User-facing chatbots where users ask similar questions in slightly different ways (e.g., "What is the pricing?" vs "How much does it cost?").

## 3. Component Caching (Prompt Prefixing)

Often, a large portion of your prompt is static (the system instructions, the RAG context), and only the user's specific query changes.

**How it works:**
Some LLM providers (like Anthropic with Prompt Caching) allow you to explicitly cache specific blocks of text within a prompt. 
1. You send the massive static context block and mark it to be cached.
2. Subsequent calls that include that exact context block are charged at a significantly reduced rate (e.g., 90% off) and process much faster.

**Best For:**
- "Chat with your data" applications where a massive document is loaded into context, and the user asks multiple questions about it.
- Agent workflows with massive, complex system prompts.

## Implementation Checklist

- [ ] Have you identified the most frequently repeated prompts in your system?
- [ ] Have you implemented a Redis cache (or similar) for exact matches?
- [ ] Are you utilizing provider-level prompt caching for large static contexts?
- [ ] Do you have a mechanism to invalidate or clear the cache when the underlying data changes?
