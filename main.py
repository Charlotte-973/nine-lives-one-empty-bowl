"""Nine lives served; the bowl stayed empty, so the cat quits in one line."""
from os import environ
from pathlib import Path

RESIGNATION_PARTS = (
    "To whom it may concern: I resign—nine lives of service,",
    "one spent waiting by an empty bowl while you said",
    "'in a minute' for years.",
)


def deliver_notice() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    sentence = " ".join(RESIGNATION_PARTS)
    (folder / "entry.txt").write_text(sentence + "\n", encoding="utf-8")
    print(sentence)


deliver_notice()
