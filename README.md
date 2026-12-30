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

Now I count those separately. Did the sheet disappear? Did any rows move? Once yesterday's date comes into view, Songil stops scrolling. After it picks a drink, I give Codex a fresh look at the screen without showing it the first answer. It has to find the date and drink on the same order.

## 250

Every run started with the date filter open. The first one answered in 43.4 seconds. The next started 1 minute 25 seconds after it and hit HTTP 429 before touching the screen.

| Run | Since previous start | Outcome |
| --- | ---: | --- |
| 1 | — | Americano in 43.4 s |
| 2 | 1 min 25 s | 10.7 s · HTTP 429, no answer |
| 3 | 8 min 44 s | Americano in 49.1 s |
| 4 | 10 min 17 s | Americano in 50.2 s |
| 5 | 10 min 14 s | Americano in 51.1 s |

**4/5** on the phone, but not three in a row back to back. The last three passed with roughly 9 to 10 minutes between starts. I don't know what the server meters.

I used a physical iPhone plugged into a Mac and checked for 5G at the start and finish.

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
