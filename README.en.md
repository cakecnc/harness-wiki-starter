# Harness Wiki Starter

**A hands-on template for keeping AI work grounded in sources and picking it up in a new chat.**

[한국어](README.md)

The wiki records **what you know and where it came from**. The harness records **what you verified and what to do next**. A fictional school garden shows how to update a summary when a source changes and resume in a fresh Codex chat without repeating completed work. The examples are synthetic; this repository contains no production harness or internal work records.

## 1. Set up and run the checker

1. Choose **Use this template → Create a new repository** on GitHub. If you're just trying it out, choose **Code → Download ZIP** and extract it. Start with a **private** repository if you plan to add real documents.
2. Open the copy in Codex. From the repository root, run the command below with Python 3.10 or later. The checker needs no extra packages or API keys. It does not modify files or make network requests.

```sh
python3 scripts/check_wiki.py
```

On Windows PowerShell, use `py -3 scripts/check_wiki.py`. The starter copy should print `OK: 3 sources match the recorded fingerprints.` Codex is only needed for the chat exercises below.

## 2. Read the sources and update what changed

| Location | What it holds |
|---|---|
| [`raw/`](raw/) | Fictional source documents |
| [`wiki/index.md`](wiki/index.md), [`wiki/status.md`](wiki/status.md) | Entry point and current summary |
| [`wiki/sources.json`](wiki/sources.json), [`wiki/log.md`](wiki/log.md) | Source fingerprints and change history |
| [`AGENTS.md`](AGENTS.md), [`HANDOFF.md`](HANDOFF.md) | Working rules and where the next chat should pick up |

1. In Codex, ask it to read `AGENTS.md`, tell you what can happen in the garden and when, and link the sources without editing files. The answer should say **check locations on Wednesday only** and **wait for approval before installation**.
2. In the demo file [`raw/03-schedule.md`](raw/03-schedule.md), change Wednesday (`수요일`) to Friday (`금요일`). Run the checker again. `STALE` means a source changed and the wiki needs to be checked against it.
3. In the same chat, apply the change with this prompt:

```text
Read AGENTS.md and HANDOFF.md. Open the changed schedule and reflect it
in wiki/status.md and wiki/log.md. Installation is still pending approval.
Refresh only the fingerprint you reviewed and rerun the checker. Record the
files checked, the result, and one next step in HANDOFF.md. Do not publish
or send anything externally.
```

## 3. Resume in a new chat

Open a fresh Codex chat in the same folder and use this prompt:

```text
Read AGENTS.md and the latest HANDOFF.md. Check the evidence against
the actual files. Don't repeat verified work. Do the one next step,
then reopen and verify the result. If you can't verify it, don't mark it done.
```

Success means adding one answer to `wiki/faq.md` with source links for **what can happen on Friday and what approval is still required**, without repeating the schedule update.

## When you use it for real work

- Update only the relevant wiki pages and log when a source changes. Check the original for important claims, and record conflicting sources rather than hiding them.
- In a handoff, record the goal, verified results and evidence, blockers, and one next step. Check whether an uncertain save actually landed before retrying it.
- A matching fingerprint tells you only that a listed source is unchanged. It does not verify factual accuracy, privacy, authorization, or the outcome of an external action.
- Keep public copies synthetic. Leave out client files, personal data, internal paths and logs, and credentials. Neither `.gitignore` nor `AGENTS.md` is a security boundary. Review both the files going into the commit and the existing Git history before publishing.

Inspired by [Andrej Karpathy’s LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). The code and examples here were written separately.
