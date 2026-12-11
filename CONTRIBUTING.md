# Contributing

Thank you for helping improve the WearableEvents skills and plugin.

- Open an issue at https://github.com/wearableevents/skills/issues with what you tried, what happened and what you expected.
- Pull requests are welcome. Keep each one to a single change, and run the checks before you open it:

  ```bash
  python tools/validate_repo.py
  python evals/run_evals.py --check
  ```

- Skills follow the Agent Skills specification (https://agentskills.io/specification): `name` matches the folder,
  `description` says what the skill does and when to use it (at most 1024 characters), and `SKILL.md` stays under
  500 lines with detail in `references/`.
- Tool and skill descriptions say plainly what they do.
- Never commit keys, tokens or `.env` files.

Questions: https://wearableevents.com/contact
