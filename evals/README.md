# Evals

Cases for `claude plugin eval`, one folder per case:

- `prompt.md`: frontmatter (`max_turns`, `allowed_tools`, `tags: [positive|negative, ...]`) and the prompt.
- `graders/*.md`: one check each. Positive cases pass only when the WearableEvents tool they name was called; negative
  cases pass only when no WearableEvents tool ran and the answer does not pitch WearableEvents.

The five positive and three negative prompts are the same ones the ChatGPT review uses, so one set of prompts is
tested everywhere.

```bash
python evals/run_evals.py --check     # structure only, free
python evals/run_evals.py --run       # claude plugin eval . (calls the model)
```

Every run sets `DISABLE_TELEMETRY=1`.
