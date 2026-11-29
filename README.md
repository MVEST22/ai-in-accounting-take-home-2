# Part 4 – Build an LLM

Practical exercise materials, organised by the seven steps in the assignment.

| Step | Contents |
| --- | --- |
| 1 – Training data | Original FineWeb JSON and extracted corpus |
| 2 – Text representation | Binary and decimal representations and GPT-4o tokenizer output |
| 3 – Train a small model | Original scripts, local training log, loss plot, generated samples, model checkpoint and sampling results |
| 4 – Base model vs. assistant | Six base-model tests, six instruct-model tests, two conversation tests and two Nobel Prize tests |
| 5 – Supervised fine-tuning | Three OpenAssistant question/answer pairs in `step5_conversations.json` |
| 6 – Hallucinations, thinking and tools | Article, identity, arithmetic and code execution experiments |
| 7 – Run a model locally | LM Studio screenshot with Qwen2.5-0.5B-Instruct |

## File notes

- The training scripts and results are preserved from the submitted archive; training and sampling were run locally on the student's computer.
- The corpus and token files are copied into Step 3 as well, because the original scripts load them from the script directory.
- The original FineWeb JSON and the sky sampling error screenshot were recovered from earlier conversation uploads.
- The binary and decimal files are deterministic reconstructions from the confirmed CyberChef input; the original saved exports were missing from the submitted archive. See the Step 2 README.
- The Python virtual environment (`.venv`) and Python cache (`__pycache__`) are excluded.

## Running the training scripts

See [Step 3 – Training](Step-3-Training/README.md) for the original local setup instructions.
