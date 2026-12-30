[Songil](../README.md) · [한국어](#시계만-바뀌었다면)

# The clock moved. Did the list?

The third run on build 246 ended with one model call left. Songil had thrown away a decision because the list looked different. I don't know which part changed. I do know that spending the last call on another swipe would leave no way to verify the answer.

I looked at three other projects before changing the screen comparison in build 247.

- [Mobile Dive · ScreenPatch](https://github.com/PallavAg/mobile-dive/blob/bef38f141ced1b81f2e3dc215d571140e64e5d50/iOS/App/ScreenPatch.swift) looks for change near a point on the screen. A tap has a point. A swipe has a whole list to check.
- [Skydive for iOS · ScreenMatch](https://github.com/JuanQuenga/skydive-ios/blob/10456012c84261a648005dc594c07bde4c5a5370/Runtime/Sources/PhoneProbeCore/ScreenMatch.swift) compares small visual signatures. Two orders can look alike on a thumbnail, so I kept the row text and positions in the comparison.
- [PhoneDive · LoopProgressGuard](https://github.com/tamtom/phonedive/blob/95ade1e8c13c6549ada6bbf00e03cf558e0b117f/ios/Runtime/Sources/PhoneProbeCore/LoopProgressGuard.swift) checks for repeated actions and oscillation. Scrolling down twice can be useful. Going from A to B to A and starting the same trip again is suspicious.

Songil builds a 48 × 80 grayscale thumbnail in memory. It compares tiles across the middle of the screen, along with the order and height of recognized text. This is an extra check for continuing a scroll that Codex already authorized. A matching image can't supply an answer. The phone still needs to check the menu on a fresh screen.

After a sheet disappears, Songil compares successive views before it continues. If the same two list views and scroll directions repeat, it stops before the fourth gesture. The clock is a test case, not a diagnosis of the failure on 246.

Nine new synthetic checks passed in the Swift app project. I also ran 247 [three times on the phone](trials.md#247).

The [small replay](../viewport.py) illustrates the comparison with invented rows and grayscale values. Try `python3 viewport.py`. This doesn't run the iPhone app or measure its speed.

## 시계만 바뀌었다면

246 세 번째 시험에서 손길은 목록이 달라졌다며 한 번 내린 판단을 버렸다. 어디가 바뀌었는지는 기록에 없다. 마지막에 남은 호출 한 번을 스크롤에 쓰면 답을 확인할 기회가 없었다.

다른 프로젝트 세 곳의 코드를 읽었다. 위 링크는 읽은 시점의 파일이다.

- **Mobile Dive**는 누른 곳 주변을 따로 비교한다. 목록을 밀었을 때는 어디를 봐야 할까?
- **Skydive for iOS**는 화면을 작게 줄여 비교한다. 주문 두 건이 작은 그림에서는 똑같아 보일 수 있어 손길에서는 글자와 위치도 함께 보기로 했다.
- **PhoneDive**는 같은 동작을 되풀이하거나 두 화면 사이를 오가는지 살핀다. 아래로 두 번 미는 건 괜찮다. 방금 나왔던 화면을 오가며 같은 동작을 반복하는 게 문제다.

247에서는 화면을 가로 48칸, 세로 80칸짜리 흑백 그림으로 줄이고 가운데 부분을 잘게 나눠 비교한다. 글자 순서와 높이도 대조한다. 코덱스가 미리 허용한 스크롤을 이어갈지 판단할 때 쓰는 보조 수단이다. 최종 메뉴는 새 화면을 보고 확인한다.

창이 사라진 뒤에는 연달아 읽은 화면이 안정됐는지 확인한다. 같은 두 목록 화면과 스크롤 방향이 반복되면 네 번째 동작 전에 멈춘다. 그림이 비슷하다는 이유만으로 답을 고르지는 않는다. 시계는 시험에 쓴 예시다. 246에서 시계 때문에 판단을 버렸는지는 모른다.

손길의 스위프트 프로젝트에서 새로 추가한 합성 검사 9개를 통과했다. 247로 [실기기 시험도 세 번 했다](trials.ko.md#247).

`python3 viewport.py --ko`로 [비교 예제](../viewport.py)를 실행할 수 있다. 가상의 행과 밝기 값만 써서 아이폰에서 얼마나 빨라지는지는 알 수 없다.
