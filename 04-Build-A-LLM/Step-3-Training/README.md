# Build an LLM — local training

Extract this ZIP into a folder. Open cmd from the address bar in that folder. Run the following commands one by one:

```bat
python -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -u train.py
.venv\Scripts\python.exe -u sample.py sky
.venv\Scripts\python.exe -u sample.py corpus
```

The training script checks the supplied token IDs against o200k_base and preserves the original token file if it needs regeneration. It trains a randomly initialized causal transformer on CPU for approximately 60 seconds of update time, excluding sampling overhead. Sampling uses the same prompt and seed before training, every 20 updates and after training. Results are written to results/. Sky sampling may report missing vocabulary rather than generate unsupported completions; corpus mode uses an exact sentence from the corpus.

No training or sampling has been run by the assistant. Keep all actual outputs for the assignment; do not upload .venv to GitHub.
