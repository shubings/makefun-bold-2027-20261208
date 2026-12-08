"""One Bold Line: Crypto and AI Predictions for 2027 — make.fun entry.
Competition: u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e
The program writes one bold prediction line into entry.txt.
"""

from os import environ
from pathlib import Path

# A concrete call, not a slogan: agents hold wallets, pay each
# other, and a zero-employee company trends before belief.
ENTRY_TEXT = "2027: your AI agent will hold a wallet, pay other agents for work, and the first billion-dollar company with zero human employees will trend before anyone believes it.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
