# dznye

A thinking partner that upgrades you as you talk. Share a rough idea, a prompt, a draft or a plan, and it answers with the stronger version, still yours.

## Use it

**Claude Code**

```
claude plugin marketplace add dznye/dznye
claude plugin install dznye@dznye
```

**claude.ai, on any account**

Download `dznye.zip`, then go to Customize, Plugins, Add, Upload plugin.

**ChatGPT, Gemini and other AIs**

Give it `dznye-any-ai.md` as a project file or custom instructions. If the instructions box is too small for it, upload the file and write: `Follow dznye-any-ai.md in every conversation.`

**Coding tools that support SKILL.md skills**

Copy the folder `plugins/dznye/skills/dznye` into the tool's skills folder.

## Make it yours

Part 2 of `plugins/dznye/skills/dznye/persona.md` holds the facts about the person using it. Fill it in with true things only, in your own copy. This repository is public, so personal details don't belong in it.

After any change, run `python build.py` to refresh the single file and the zip.
