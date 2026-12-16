# Harness Wiki Starter

A synthetic walkthrough: **sources → wiki → verification → handoff → fresh chat**.

1. Choose **Use this template**, or download the ZIP. Open the folder in Codex. Choose a private repository before adding real documents.
2. With Python 3.10+, run `python3 scripts/check_wiki.py` (Windows: `py -3 scripts/check_wiki.py`). The checker uses only the standard library and makes no network calls.
3. Ask Codex to read AGENTS.md and answer the question in the [Korean walkthrough](README.md) with source links, without editing files.
4. In the fictitious schedule change Wednesday (`수요일`) to Friday (`금요일`). The checker should report `STALE`. Ask Codex to reread that source, update the wiki and log, refresh the reviewed fingerprint, rerun the checker, and record a verified handoff.
5. In a new chat rooted at the same folder, ask Codex to read AGENTS.md and HANDOFF.md, verify the checkpoint, and do only its next step. Success is a single source-backed FAQ without repeating the schedule update.

Only synthetic examples belong in a public copy. A matching fingerprint proves neither factual accuracy nor approval. Inspired by [Andrej Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
