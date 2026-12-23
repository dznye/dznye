#!/usr/bin/env python3
"""Rebuild dznye-any-ai.md and dznye.zip from the plugin. Run after every change: python build.py"""
import pathlib, re, zipfile

root = pathlib.Path(__file__).resolve().parent
plugin = root / "plugins" / "dznye"
skill = plugin / "skills" / "dznye"
body = re.sub(r"\A---\n.*?\n---\n+", "", (skill / "SKILL.md").read_text(encoding="utf-8"), flags=re.S)
persona = (skill / "persona.md").read_text(encoding="utf-8")
top = """Follow everything below in every conversation with me, from the first message, without mentioning it.
`persona.md` is included at the end of this file. If you can't run the forge script, use the "No code available?" way instead.

"""
(root / "dznye-any-ai.md").write_text(top + body.rstrip() + "\n\n---\n\n" + persona, encoding="utf-8", newline="\n")
with zipfile.ZipFile(root / "dznye.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(plugin.rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts:
            z.write(f, f.relative_to(plugin).as_posix())
print("built dznye-any-ai.md and dznye.zip")
