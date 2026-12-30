"""손길의 조회 판정을 살펴보는 합성 예제. 네트워크와 기기 조작은 없다."""
from __future__ import annotations
from argparse import ArgumentParser
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Order:
    day: str
    menu: str
    status: str = "수령"


@dataclass(frozen=True)
class Frame:
    # 순서쌍은 주문과 화면 안의 세로 위치를 나타낸다.
    rows: tuple[tuple[Order, int], ...]
    sheet: str = ""


@dataclass
class Result:
    closed: int = 0
    moved: int = 0
    answer: str = ""
    reason: str = ""


today = Order("오늘", "아메리카노")
yesterday = Order("어제", "아메리카노")
first = Frame(((today, 75),))
second = Frame(((today, 15), (yesterday, 72)))
start = replace(first, sheet="기간 설정")

# 각 장면은 창이 열린 화면, 닫은 뒤, 목록을 민 뒤, 다시 확인한 화면 순서다.
SCENES = {
    "ok": (start, first, second, second),
    "changed": (start, first, second, Frame(((today, 15), (Order("그제", "아메리카노"), 72)))),
    "stuck": (start, first, first, first),
    "popup": (start, first, replace(second, sheet="새 안내"), second),
    "limit": (start, first, second, None),
}


def read(frame: Frame, day: str) -> Order | None:
    matches = [row for row, _ in frame.rows if row.day == day and row.status == "수령"]
    return matches[0] if len(matches) == 1 else None


def judge(before: Frame, opened: Frame, moved: Frame, check: Frame | None,
          day: str = "어제") -> Result:
    """화면 기록을 채점한다. 먼저 읽은 메뉴를 두 번째 판독에 넘기지 않는다."""
    result = Result()
    if not before.sheet or opened.sheet:
        result.reason = "창이 닫혔는지 확인 못 함"
        return result
    result.closed = 1
    if moved.sheet:
        result.reason = "다른 창이 목록을 가림"
        return result
    # 고정 문구가 바뀌어도 같은 주문의 위치가 그대로라면 이동으로 세지 않는다.
    if not any(row == other and y - new_y > 4
               for row, y in opened.rows for other, new_y in moved.rows
               if sum(r == row for r, _ in opened.rows) == 1
               and sum(r == row for r, _ in moved.rows) == 1):
        result.reason = "목록 이동 미확인"
        return result
    result.moved = 1
    candidate = read(moved, day)
    if candidate is None:
        result.reason = "해당 날짜의 수령 건을 하나로 좁히지 못함"
    elif check is None:
        result.reason = "검증 중 429 (모의 응답)"
    elif check.sheet or read(check, day) != candidate:
        result.reason = "다시 읽었을 때 날짜·메뉴·수령 상태가 일치하지 않음"
    else:
        result.answer = candidate.menu
    return result


EN = {
    "기간 설정": "Date filter", "새 안내": "New popup",
    "오늘": "Today", "어제": "Yesterday", "그제": "Two days ago",
    "수령": "Picked up", "아메리카노": "Americano",
    "창이 닫혔는지 확인 못 함": "Sheet dismissal unconfirmed",
    "다른 창이 목록을 가림": "A popup covers the list",
    "목록 이동 미확인": "No confirmed list movement",
    "해당 날짜의 수령 건을 하나로 좁히지 못함": "No unique pickup on that date",
    "검증 중 429 (모의 응답)": "Simulated HTTP 429 during verification",
    "다시 읽었을 때 날짜·메뉴·수령 상태가 일치하지 않음": "Date, drink or pickup status changed",
}


if __name__ == "__main__":
    parser = ArgumentParser(description="Replay a synthetic coffee lookup / 커피 조회 재현")
    parser.add_argument("scene", choices=SCENES, nargs="?", default="ok")
    parser.add_argument("--ko", action="store_true", help="한국어로 보기")
    args = parser.parse_args()
    frames = SCENES[args.scene]

    def tr(text):
        return text if args.ko else EN.get(text, text)

    steps = ("처음", "창 닫기", "목록 이동", "다시 읽기") if args.ko else (
        "Start", "Dismiss", "Scroll", "Verify")
    for step, frame in zip(steps, frames):
        if frame is None:
            text = "429"
        else:
            text = tr(frame.sheet) or " / ".join(
                f"{tr(r.day)} {tr(r.menu)} ({tr(r.status)}, y={y})" for r, y in frame.rows)
        print(f"{step:<8} {text}")
    result = judge(*frames)
    if args.ko:
        print(f"창 닫힘 {result.closed}회 · 목록 이동 {result.moved}회")
        print("답변 · " + result.answer if result.answer else "보류 · " + result.reason)
    else:
        print(f"Sheets closed: {result.closed} · List scrolls: {result.moved}")
        print("Answer: " + tr(result.answer) if result.answer else "Withheld: " + tr(result.reason))
