# Token Budget Template

Compute cost is your primary Cost of Goods Sold (COGS). If you do not actively manage your token budget, a single power user can destroy your margins.

Use this template in conjunction with the `token_budget_calculator.py` script.

## 1. The Core Workflow Definition
**Workflow Name:** [e.g., Daily Contract Ingestion]
**Average Inputs per Workflow:** [e.g., 10 pages of text]
**Average Outputs per Workflow:** [e.g., 1 page summary]

## 2. Model Selection & Routing
*Do not use GPT-4o for everything. Route simple tasks to smaller, cheaper models.*

| Step | Task | Selected Model | Est. Input Tokens | Est. Output Tokens | Cost per 1k (In/Out) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | OCR / Text Extraction | Claude 3 Haiku | 5,000 | 500 | $0.00025 / $0.00125 |
| 2 | Clause Analysis | GPT-4o | 5,500 | 1,000 | $0.00500 / $0.01500 |
| 3 | JSON Formatting | GPT-4o-mini | 1,000 | 500 | $0.00015 / $0.00060 |

## 3. Cost Calculation (Per Execution)

- **Step 1 Cost:** [$X.XX]
- **Step 2 Cost:** [$X.XX]
- **Step 3 Cost:** [$X.XX]
- **Total Cost per Execution:** [$X.XX]

## 4. Margin Analysis (Per User / Per Month)

- **Expected Executions per User/Month:** [e.g., 100]
- **Total Compute Cost per User/Month:** [$X.XX * 100 = $Y.YY]
- **Subscription Price:** [$Z.ZZ]
- **Gross Margin:** [ (Price - Compute Cost) / Price ]

*Target Margin: > 80%*

## 5. Optimization Strategies
If your margin is below 80%, which strategies will you implement?

- [ ] **Prompt Compression:** Removing unnecessary instructions or examples from the prompt.
- [ ] **Caching:** Storing the results of common queries so the LLM does not need to re-process them.
- [ ] **Model Downgrading:** Moving a reasoning task from a large model to a smaller, fine-tuned model.
- [ ] **Batch Processing:** Grouping multiple requests into a single prompt to save on input token overhead.
