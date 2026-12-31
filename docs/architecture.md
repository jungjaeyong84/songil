# How an AI agent controls iPhone and Mac apps: Songil's architecture

**English** · [한국어](architecture.ko.md)

![Songil architecture: a shared core, a Mac layer and an iPhone layer, and the apps they work with](images/songil-architecture.png)

I drew this on January 1, 2027, partly because I kept fixing the same thing twice. A change on the iPhone had to be made again on the Mac. Now most of Songil is written once.

The orange tags matter. *Untested* means the code is there and passes its unit tests, but I haven't seen it work for real yet.

## 1. Shared

This is the assistant itself. It takes a request, asks Codex for the next step, does it, looks at the screen again and decides whether that worked. It doesn't know if it's running on a Mac or a phone.

Two parts I care about most:

- **The vault.** I type a password in once and it stays in the device's Keychain. Codex can say "fill in the password here", but it never receives the password.
- **Asking before paying.** Codex decides which button spends money. I tried a list of words like "pay" and "order" first, and it blocked buttons that were perfectly safe. So the list is gone. What stayed is the question: shop, item, price, and then it waits for me.

There's also a small bear at the top of the chat. It holds a magnifying glass when Songil is looking through an app and a card when it's paying. It only shows what the code is really doing at that moment.

## 2. Mac and iPhone

Each device only has to know how to open an app, read it, tap and type.

On the Mac that goes through macOS accessibility. On the iPhone an XCUITest runner does it on the phone itself, with no mirroring and no jailbreak. It has worked on 5G with Wi-Fi off. The cable was still plugged in to send requests, so running it entirely on its own is still on my list.

## 3. Everything else

There are two ways to reach an app.

**By looking.** Coupang Eats, PassOrder, KakaoTalk. There's no code for any of them. Songil reads whatever is on the screen and works it out, which is slow but means a redesign doesn't break it by definition.

**Directly.** My Obsidian notes, the calendar, reminders. No screen involved, so it's quicker and uses less of my weekly Codex limit. Searching my notes takes under 0.3 seconds on the Mac. Lines that look like passwords or account numbers are dropped before anything is sent to Codex.

Each direct connection is one small file. If I delete it, the rest still runs.

## Spending less Codex

I hit 98% of my weekly limit on New Year's Day, so this became a design problem.

- When a request works, Songil remembers which buttons it pressed. Next time it presses them again and only asks Codex when there's something to choose. In a simulated run that took it from four calls to one.
- The morning brief and calendar reminders don't use Codex at all.
- Notifications are shortened by Apple's on-device model. I don't let that model answer questions of fact. I asked it about the weather and it told me it was sunny. It had no way of knowing.

[Back to the README](../README.md) · [Field notes](trials.md)
