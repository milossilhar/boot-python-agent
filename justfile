@default:
  just --list

alias r := run
@run prompt:
  uv run main.py {prompt}