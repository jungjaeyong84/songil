"""Two offline examples with invented data. No access to Messages or devices."""

from argparse import ArgumentParser
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Row:
    kind: str
    thread: str
    unread: bool


def unread_conversations(rows: Iterable[Row]) -> int:
    return len({row.thread for row in rows if row.kind == "message" and row.unread})


def receive(chat: dict[str, str], message_id: str, text: str) -> bool:
    """In this example, a retry keeps its ID. A new message gets a new ID."""
    if message_id in chat:
        return False
    chat[message_id] = text
    return True


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ko", action="store_true", help="한국어로 보기")
    ko = parser.parse_args().ko

    rows = [Row("divider", "coffee", True), Row("message", "coffee", False)]
    print("안 읽은 줄:" if ko else "Unread rows:", sum(row.unread for row in rows))
    print("안 읽은 대화:" if ko else "Unread conversations:", unread_conversations(rows))

    chat = {}
    text = "가는 중이야." if ko else "On my way."
    added, skipped = ("기록", "건너뜀") if ko else ("added", "skipped")
    for message_id in ("A", "A", "B"):
        result = added if receive(chat, message_id, text) else skipped
        print(f"{message_id}  {text}  → {result}")
    print("대화에 남은 문자:" if ko else "Chat entries:", len(chat))


if __name__ == "__main__":
    main()
