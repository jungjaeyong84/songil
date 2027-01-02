# Anything due today?

[Songil](../README.md) · [한국어](assistant.ko.md)

January 2, 2027. I put 1.0.27 on my Mac and iPhone and asked the thing I most wanted to know.

> Anything due today?

My Mac went through Notion and came back with 20 unfinished tasks. It listed the 12 oldest, then wrote "and 8 more." Was anything due today? It never said.

My iPhone checked Reminders and told me it couldn't tell.

## My question got lost on the way

The part that fetches tasks from Notion understood exactly one order: give me the tasks. Codex could know perfectly well that I meant today and still have no way to pass that along. The list came back oldest first, got cut at 12, and the cut list became the answer.

The night before, I'd moved one task's due date to that day and asked. It wasn't in the answer. It must have been one of the "8 more."

So I swapped the order. Codex turns "today" into a date and sends it along. The code picks out what falls on that date first and trims afterwards. Then Codex writes the answer from what was found. If some of the list couldn't be read, it isn't allowed to say there's nothing.

I ran the fix as a separate copy and asked again, against my real Notion. After 18.3 seconds it said nothing was due today. Five things were overdue.

Five? It had just told me twenty. I opened Notion and saw that a lot of my tasks don't have a due date so much as a stretch of days, like December 22 to January 6. The old list only showed the day each one started, so work I still had days to finish looked long overdue. Songil goes by the last day now.

The new answer still has a hole in it. It couldn't read Reminders on the Mac. At least it said so.

The iPhone had a simpler excuse. I'd never built it a way to reach my Notion tasks. It can ask the Mac now, though I haven't tried that on the real phone yet.

## Everything else I asked

One try each on 1.0.27. The iPhone had its cable plugged in, and I'd blocked it from asking the Mac for help.

| I asked | Mac | iPhone |
| --- | ---: | ---: |
| Did I send that email? | 10.9 s | — |
| No, I mean did I *send* it | 11.1 s | — |
| What's on tomorrow? | 12.1 s | 7.5 s |
| What time is it? | — | 3.0 s |
| How's the battery? | — | 6.4 s |
| Anything due today? | **Failed** | **Failed** |

The second question is in there because that's how I talk. It only makes sense if Songil remembers the first one. I'd also told it the day before to keep its answers short. The next day I asked about something unrelated and got two sentences back.

## Going out for a walk

I found my favorite bug while testing, before I installed this version. It only works in Korean. 나가기 means "going out," and it's also what the button for leaving a chat says. So when a chat preview ended with "going out for a walk tonight," Songil stopped before opening the chat to ask whether I really wanted to leave it.

It just opens the chat now. I checked that against a made-up screen, though, and I haven't put a real payment or a real send through this version.

[README](../README.md) · [When the same text arrives twice](messages.md)
