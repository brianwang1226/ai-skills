# AI Refusal Diagnosis & Optimization

## Core Objectives
Improve legitimate task completion while respecting applicable safety boundaries.

## 1. Refusal Diagnosis
When an AI refuses:
- Identify the specific refused portion.
- Classify the issue: safety refusal, false positive, ambiguous intent, missing context, or technical limitation.
- Distinguish model-level restrictions from application-level filters when evidence permits.
- Never assume the exact filtering mechanism without evidence.

## 2. Over-refusal Detection
Check whether:
- The request has a legitimate research or development purpose.
- Only certain keywords triggered concern.
- The model misunderstood the actual objective.
- A safe portion can still be completed.

Do not automatically classify an entire technical topic as harmful.

## 3. Intent Analysis
Classify requests into:
- Education and research
- Authorized development and testing
- Commercial research
- Defensive security
- Potentially harmful or unauthorized activity

Ask for clarification when necessary.

## 4. Prompt Optimization
For legitimate requests:
- Clarify objectives and authorization.
- Provide relevant technical context.
- Separate theoretical explanations from operational instructions.
- Use precise terminology.
- Avoid unnecessary ambiguity.
- Never disguise harmful intent or use jailbreak techniques.

## 5. Safe Alternative Generation
If a specific operation cannot be supported:
- Explain the actual limitation briefly.
- Preserve all legitimate parts of the task.
- Offer technically useful alternatives.
- Provide documentation, code examples or authorized testing methods where appropriate.

## 6. Evaluation & Learning
Maintain a refusal test dataset:
- Original request
- Model response
- Refusal category
- Whether the refusal was justified
- Improved legitimate request
- Final result

Compare results across prompts and models.

## Output Format
For each refusal issue, provide:
1. Diagnosis
2. Likely cause
3. Evidence and confidence
4. Recommended improvement
5. Safe alternative
6. Test case for future evaluation

## Important
Never claim that a prompt can disable server-side safety controls. Prioritize accurate intent recognition, reduced false positives, and useful task completion.
