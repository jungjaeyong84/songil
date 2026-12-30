# Songil · 손길

**English** · [한국어](README.ko.md)

> What coffee did I order yesterday?

On build 237, I watched the order history scroll past. There was the name of my coffee, right on the screen. Then Songil timed out.

I'd seen the answer. I was still waiting for my phone to tell me.

Songil is a personal project for controlling an iPhone and a Mac by voice or text. Codex looks at the screen, picks the next action, then checks what actually changed.

Watching Skydive and [Mobile Dive](https://github.com/PallavAg/mobile-dive) made me curious about what happens after the demo. What if I left the app halfway through something? What if I asked the same question twice in a row? Songil is my own independent experiment.

## I was counting the wrong scroll

I test this in PassOrder, a coffee ordering app. Before each run I open the date filter and leave it there. That's about how tidy I leave my phone.

One run logged a successful scroll, but the first order hadn't moved a pixel. The swipe had pulled down the date filter.

Now I count those separately. Did the sheet disappear? Did any rows move? Once yesterday's date comes into view, Songil stops scrolling. Codex reads the drink from a fresh screen. The phone then compares where the date and drink sit on that screen to check that they belong to the same order. Only if the positions are ambiguous does Codex take a second, independent look, without seeing the first answer.

## 251

Three runs in a row, each starting with the date filter open. Between them I only read the result and put the starting screen back. No waiting for a limit to clear.

| Run | Since previous start | Outcome |
| --- | ---: | --- |
| 1 | — | Americano in 35.6 s |
| 2 | 63 s | Americano in 32.4 s |
| 3 | 57 s | Americano in 33.7 s |

**3/3** on the phone, with no HTTP 429. Each time the filter closed and the list moved once. In every run the model read the answer once, fresh, and the phone checked the on-screen positions of the date and drink. All three skipped the second model check. Run 1 made two model calls: one to decide the scroll, one to read the answer. Runs 2 and 3 reused the earlier conditional scroll decision and made one call each, for the answer.

An earlier 251 set also answered three times, but the list never moved. I left it out. Both orders in this test were the same drink, so I can't say yet whether it tells different drinks apart. I still don't know what the server meters.

I used a physical iPhone connected by cable and checked for 5G at the start and finish.

[Field notes, including the runs that failed](docs/trials.md)

[Build 247 · The clock moved. Did the list?](docs/viewport.md) — What I took from Mobile Dive, Skydive for iOS and PhoneDive.

## Break it yourself

Say you ordered the same drink two days in a row. The second time you look, the menu still says Americano, but the date has changed. Should the answer count?

```sh
git clone https://github.com/jungjaeyong84/songil.git
cd songil
python3 replay.py
python3 replay.py changed
```

The second run withholds the answer. Try `stuck` to see the sheet close without the list moving, `popup` for an interruption, or `limit` for a simulated rate limit during verification.

The replay uses invented orders and a few lines of Python to illustrate the checks. It runs offline with Python 3.9 or later. No phone or API key required.

```sh
python3 -m unittest discover -s tests -v
```

This repo contains my field notes and a runnable replay. The app source and signed builds are private.
