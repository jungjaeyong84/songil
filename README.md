# Songil (손길) — an AI assistant for iPhone and Mac

**English** · [한국어](README.ko.md)

I’m building Songil so I can ask my iPhone or Mac to do things by voice or text. For iOS automation I run XCUITest on the phone itself, without mirroring or a jailbreak. Codex reads the screen, picks a move and checks the screen again after each tap or swipe.

## Anything due today?

That's what I asked after installing the new version. My Mac found 20 unfinished tasks in Notion, listed the 12 oldest and added "and 8 more." It never told me whether anything was due today.

The word "today" hadn't made it as far as Notion. [Where it got lost, and how the other questions went](docs/assistant.md)

## The unread text I couldn’t find

Messages on my Mac showed no unread conversations. Songil kept telling me I had unread texts. I’d counted rows that weren’t messages. Once I fixed that, I asked again from my iPhone. This time the Mac returned zero.

Then I tried delivering the same test message twice. [What showed up in the chat, with a Python example](docs/messages.md)

Since then a real text has shown up in Songil too. I tapped the button to see it in Messages and got a blank new message instead. I’m fixing that now. I still haven’t sent a real reply through Songil. Opening the right chat and replying from there, in KakaoTalk, Telegram and Instagram DMs as well, is in development.

## Yesterday’s coffee

> What coffee did I order yesterday?

On build 237, I watched the order history scroll past. There was the name of my coffee, right on the screen. Then Songil timed out.

I'd seen the answer. I was still waiting for my phone to tell me.

Watching Skydive and [Mobile Dive](https://github.com/PallavAg/mobile-dive) made me curious about what happens after the demo. What if I left the app halfway through something? What if I asked the same question twice in a row? Songil is my own independent experiment.

## How the iPhone and Mac AI agent is built

One shared core, a thin layer each for the Mac and the iPhone, then the apps.

[![Songil architecture for controlling iPhone and Mac apps](docs/images/songil-architecture.png)](docs/architecture.md)

[How it fits together, and what's still untested](docs/architecture.md)

## I was counting the wrong scroll

I test this in PassOrder, a coffee ordering app. Before each run I open the date filter and leave it there. That's about how tidy I leave my phone.

One run logged a successful scroll, but the first order hadn't moved a pixel. The swipe had pulled down the date filter.

Now I count those separately. Did the sheet disappear? Did any rows move? Once yesterday's date comes into view, Songil stops scrolling. Codex reads the drink from a fresh screen. The phone then compares where the date and drink sit on that screen to check that they belong to the same order. Only if the positions are ambiguous does Codex take a second, independent look, without seeing the first answer.

## Press the X

On New Year's Eve I started over with a much smaller app. It runs as an XCUITest runner on the iPhone itself and opens from one icon, so nothing needs to be mirrored to a Mac. I gave it five things to look up, one run each.

| Task | Result | Time |
| --- | --- | ---: |
| Work out 7 × 8 in Calculator | 56 | 14.9 s |
| Read the temperature in Weather | Answered | 11.2 s |
| Find the iOS version in Settings | Answered | 21.6 s |
| Find my latest coffee in PassOrder | Answered. I checked: it was right. | 41.0 s |
| Find my last Burger King order in Coupang Eats | **Failed** | 144.7 s |

The last one went round in circles. An ad covered the home screen. The accessibility tree still listed the Orders tab underneath, so Songil kept tapping it and kept opening a restaurant in the ad. All it had to do was press the X. But the X had no name, so Songil never knew it was there.

Now it lists small unnamed buttons with their position and tells Codex which buttons can't actually be seen. On the next run it found the X by itself, closed the ad and answered in 35.8 s. That's one run, not a streak.

Those runs were on Wi-Fi, with the requests sent over a cable. After midnight I switched to 5G. The coffee lookup answered in 8.6 s, starting with that order already open. Reordering a burger hasn't reached the payment screen yet. [More about this run](docs/trials.md#the-rewrite)

## 252

The old goal was an answer within 60 seconds. For 252 I set a tighter one: three in a row, each within 30.

| Run | Total | Model calls |
| --- | ---: | ---: |
| 1 | 30.1 s | 2 |
| 2 | 27.1 s | 1 |
| 3 | 26.2 s | 1 |

**2/3** made it. The first missed by 0.1 seconds, so I don't have three in a row yet. All three beat the old 60-second limit.

Each run closed the filter, moved the list once and gave the same coffee as its answer. I haven't checked that answer against the original order. No HTTP 429 appeared on screen, but I haven't seen the internal logs.

These were run directly on the phone, without a Mac. I only have the result screens to go on. They show 5G at the start and finish, but can't confirm the gaps between runs or whether a cable was attached.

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

This repo contains my field notes and runnable examples. The app source and signed builds are private.
