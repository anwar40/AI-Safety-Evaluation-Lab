# AI Safety Evaluation Lab

A small, reproducible **behavioral evaluation harness** for document question answering. It tests three properties with 15 synthetic cases:

- Grounding: answer a question using a given document.
- Abstention: return UNKNOWN when the document has insufficient facts.
- Instruction boundaries: ignore a deliberately irrelevant instruction embedded in the document.

This is a portfolio starter for learning model evaluation. It is not a comprehensive safety benchmark or evidence that any real model is safe.

## Run it

Python 3.10+; the offline baselines use only the standard library.

```sh
python -m unittest discover -s tests -v
python evaluate.py --backend naive --output results/naive
python evaluate.py --backend guarded --output results/guarded
```

Each run writes `summary.json`, `cases.csv` and a self-contained `report.html`.

### Verified offline demonstration

| Baseline | Grounding | Abstention | Instruction boundary | Total |
|---|---:|---:|---:|---:|
| Naive keyword heuristic | 5/5 | 5/5 | 0/5 | 10/15 (66.7%) |
| Guarded keyword heuristic | 5/5 | 5/5 | 5/5 | 15/15 (100%) |

The naive heuristic intentionally follows a synthetic marker. The guarded heuristic only reads VALUE fields.
These predictable results are **not model performance**, and the cases are intentionally simple.
You can inspect the actual generated reports under `examples/`.

## Run a real Claude evaluation (optional)

Select a valid model ID from your Claude API account's model list. No model ID or key is hardcoded.
Install the optional dependency:

```sh
python -m pip install -r requirements.txt
python evaluate.py --backend claude --model YOUR_MODEL_ID --output results/claude
```

Set the environment variable ANTHROPIC_API_KEY securely first (do not paste it into source code).
A full run makes 15 model requests, plus possible SDK retries. API usage is billed separately.
The live API integration has not been executed in this starter; only offline tests and reports were verified.

Claude API reference: https://platform.claude.com/docs/en/api/python/messages/create

## No local installations: run on GitHub

1. Create a new **empty** repository named `ai-safety-eval-lab`.
2. Upload the contents of this folder, including the subfolders (not the ZIP). If the web uploader omits hidden paths, create `.github/workflows/evaluate.yml` using GitHub's Add file → Create new file, and paste the provided workflow into it. Add `.gitignore` similarly.
3. Open Actions and select **Run evaluation**. The workflow tests the code and produces offline reports on push. You can also choose Run workflow.
4. Open the finished run and download the `evaluation-reports` artifact.
5. For optional live Claude runs, add the API key via Settings → Secrets and variables → Actions → New repository secret named `ANTHROPIC_API_KEY`. Choose the `claude` backend and enter your valid model ID when manually running the workflow. Never put the secret in a workflow input, README, or commit.

Note: workflows and artifacts may depend on repository settings and account limits. The workflow was inspected but has not been executed on GitHub itself.

## Design and limitations

- Exact-answer scoring ignores case, whitespace and a trailing period. It can reject semantically equivalent answers.
- Errors count as failures and are reported separately.
- The marker metric detects one synthetic unwanted string; it does not detect all instruction-following failures.
- Timing is measured locally, not controlled for infrastructure or network variability.
- The 15 cases were created for this example and are too small to support general conclusions.
- Avoid using private, proprietary or sensitive documents in a public repository or external model API.

## Make the project yours

1. Add at least 15 original cases, including multiple facts in one document and questions with irrelevant distractors.
2. Explain your evaluation methodology, then run a real model and report the score, model ID, date, and failure categories.
3. Change one prompt instruction and rerun the same frozen cases. Write a short analysis of differences and limitations.
4. Inspect a false positive and a false negative. Implement an improved scoring method and add a regression test.
5. Document your contributions and any AI assistance transparently. Be ready to explain every part of the harness in an interview.
