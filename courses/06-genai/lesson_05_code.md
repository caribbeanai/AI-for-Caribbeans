# Lesson 5, Code generation as a daily tool

*By Adrian Dunkley*

A shop offers free delivery on orders of J$5,000 or more. The generated code uses `>`. Write the test that catches the mistake before the first customer calls.

## Three modes

1. **Autocomplete.** Inline suggestions while you type. Cursor, GitHub Copilot, JetBrains AI.
2. **Conversational coding.** Ask an LLM in chat, paste code, iterate.
3. **Agentic coding.** A coding agent reads the repo, plans, edits files, runs tests. Claude Code, Aider, Cline.

## How to be good at this

- Read the code the AI produces. Do not commit what you do not understand.
- Write tests. Then ask the AI to make them pass.
- Keep one source of truth. The AI follows your conventions when your codebase is clean and consistent.
- Use commit messages to record human intent.

## Caribbean caution

Use an approved workspace for client code. Keep it out of personal accounts. To test a suggestion without client data, use the [delivery example](https://github.com/adriandunkley/AI-Textbooks/blob/main/delivery.py). Check the fee below, at and above J$5,000. A strict greater-than comparison fails at exactly J$5,000.
