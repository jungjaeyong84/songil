"""Small offline illustration of the build 247 viewport comparison."""
from dataclasses import dataclass, replace
import sys


@dataclass(frozen=True)
class View:
    rows: tuple[tuple[str, int], ...]
    gray: bytes
    popup: bool = False


def same(a: View, b: View) -> bool:
    if a.popup or b.popup or len(a.gray) != 3840 or len(b.gray) != 3840:
        return False
    if len(a.rows) != len(b.rows) or len(a.rows) < 6:
        return False
    if any(t != u or abs(y - z) > 1 for (t, y), (u, z) in zip(a.rows, b.rows)):
        return False
    for y in range(4, 76, 4):
        for x in range(0, 48, 6):
            offsets = (48 * j + i for j in range(y, y + 4) for i in range(x, x + 6))
            if sum(abs(a.gray[i] - b.gray[i]) for i in offsets) > 120:
                return False
    return True


def oscillating(path):
    """Each entry is the view before a gesture and its direction."""
    if len(path) < 4:
        return False
    (a, first), (b, second), (c, third), (d, fourth) = path[-4:]
    return (first == third and second == fourth and not same(a, b)
            and same(a, c) and same(b, d))


base = View(tuple((str(i), 10 * i) for i in range(1, 7)), bytes([200]) * 3840)
clock = replace(base, gray=bytes(8) + base.gray[8:])
next_page = replace(base, rows=base.rows[1:] + (("7", 70),))
popup = replace(base, popup=True)
cycle = [(base, "down"), (next_page, "up"), (clock, "down"), (next_page, "up")]

if __name__ == "__main__":
    ko = "--ko" in sys.argv
    for en, kr, value in [
        ("Clock only, same list", "시계만 변경, 같은 목록", same(base, clock)),
        ("New row, same list position", "새 행 등장, 같은 위치", same(base, next_page)),
        ("Popup, same unobstructed view", "팝업 등장, 가림 없는 같은 화면", same(base, popup)),
        ("Repeated round trip", "같은 화면 왕복", oscillating(cycle)),
    ]:
        print(kr if ko else en, value)
