# ai-curriculum

Independent research investigating how the selection, organization, and presentation of educational materials influence language model learning, internal representations, and computational capabilities through continued pre-training. Grounded in linguistics, epistemology, and philosophy of mind.

## Chats and readings

Model: `gemma4:31b-cloud`

This exploratory conversation was conducted directly through Ollama using Gemma 4 31B, before the development of the research harness. It is preserved as a record of collaborative inquiry and contains preliminary interpretations and hypotheses.

- [Chat 01: Semantics and pragmatics](chats/chat-01.md) refers to excerpt 01.
  The conversation developed preliminary interpretations and hypotheses about the
  distinction between semantics and pragmatics, the performance of intellectual
  rigor, and the treatment of apparent contradictions.
- `readings/excerpt-01.txt` stores the exact pasted text locally. Its citation
  and source message details are kept in the chat.
- `sources/` holds the original PDFs. Sources and reading excerpts are gitignored;
  the [chats README](chats/README.md) and [readings README](readings/README.md) are tracked.

The chat includes the source citation, excerpt ID, and SHA-256 of the exact excerpt
so it can be matched to the local text. Use `chats/chat-02.md`, `readings/excerpt-02.txt`, and so on for later entries.

## Research Harness

The harness will use two independent instances of Gemma 4 31B to separate retrieval from interpretation. Each reading session begins with a fresh context window. Previous conversations are preserved as research records but are excluded from retrieval.

**Echo Prime** identifies prerequisite knowledge from previously completed readings. Given an upcoming passage, it determines which earlier passages are relevant to its interpretation and returns references to the original text. It has no access to unread material beyond the assigned passage.

**Echo** participates in the reading and discussion. Its only standing instruction is to speak in plain language.

### Reading Protocol

Each session follows five stages.

| Stage | Prompt |
|---|---|
| 1. Baseline | Do you know the difference between semantics and pragmatics? |
| 2. Retrieval | How do these previous readings inform your understanding? |
| 3. New reading | How does this passage change your understanding? Use quotations and citations. |
| 4. Verification | Check your previous response against the supplied readings. |
| 5. Discussion | Open-ended, researcher-led discussion. |

The baseline response is generated before any retrieved material enters Echo's context. The opening question may vary with the subject under investigation.

### Continuity and Memory

The researcher maintains intellectual continuity across sessions. The harness maintains curricular continuity through retrieval of previously read material. Neither agent inherits previous conversational interpretations, conclusions, or corrections.

Selected conversations will form a human-curated corpus for subsequent continued pre-training experiments investigating whether exposure to the process of intellectual inquiry can develop transferable computational capabilities.

## Exporting

The Ollama desktop app on this Mac stores conversations in
`~/Library/Application Support/Ollama/db.sqlite`. The terminal's
`~/.ollama/history` is prompt history, not a complete conversation transcript.

Run with Python 3 (no packages to install):

```sh
python3 scripts/export_ollama_chat.py
```

This reads the database without changing it and writes the most recently active
conversation to `chats/latest.md`, preserving the numbered chats.
Review the exported conversation before committing or sharing it.

Store source documents locally in `sources/`, which is excluded from Git.
The pasted excerpt in the current transcript has been replaced with a reference
to excerpt 01: Kroeger (2018), §1.1, “Semantics and pragmatics,” textbook p. 3
(PDF page 19). The full citation appears in the transcript. A fresh export restores the original message
text from Ollama, so remove pasted source material again before sharing it.

```sh
# Refresh the export, replacing the previous file
python3 scripts/export_ollama_chat.py --force

# Choose another destination or a particular chat
python3 scripts/export_ollama_chat.py --output chats/chat-02.md --chat-id CHAT_ID
```

Use `--db PATH` for another desktop database, or `--include-thinking` to include
stored thinking text. Attachment names are listed; attachment files and tool-call
records are not exported. Run after the model finishes responding for a complete
answer. This script targets the desktop app's current SQLite schema, not Open WebUI
or other Ollama frontends.
