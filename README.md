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

## 247

I opened the date filter at the top of the list before each run. On the first try, Songil scrolled three times. On the second, it didn't get as far as closing the filter.

| Run | Sheets closed | List scrolls | Model calls attempted | Outcome |
| --- | ---: | ---: | ---: | --- |
| 1 | 1 | 3 | 4 | 47.4 s · No answer. One call reserved for verification. |
| 2 | 0 | 0 | 2 | 14.0 s · HTTP 429 on the first screen decision. |
| 3 | 1 | 3 | 4 | 48.0 s · Stopped at the same point as run 1. |

**0/3** on the phone. I waited out the 500 seconds the server requested after run 2. Runs 1 and 3 hit a different limit, one I wrote myself. Picking the app used one call, closing the sheet used another, and two more went into scrolling. The phone made the third scroll on an existing instruction. I had saved a call to check the answer, but there was no answer to check.

The iPhone was plugged into a Mac for setup and launch. The iPhone performed the gestures. Codex ran on the server. The Mac app was closed. I checked for 5G when the iPhone runner started and finished.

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
