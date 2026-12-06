from pathlib import Path

PROMPT_FILE = Path(__file__).resolve().parent / "prompts" / "system.txt"
SYSTEM_PROMPT = PROMPT_FILE.read_text(encoding="utf-8")
