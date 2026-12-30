[Songil](../README.md) · [한국어](trials.ko.md)

# The coffee test

I start the clock when I send the question and stop when Songil replies with the drink. A pass requires closing the date filter, moving the list, and answering within 60 seconds without an HTTP 429. No orders are placed.

Setup is outside the timer. App switching, screen reads and model latency are inside it. A server-requested wait between runs breaks the streak, even if the next run passes.

## What changed

| Build | Observation |
| --- | --- |
| 234 | The sheet moved. The list didn't. A single scroll counter hid the difference. |
| 237 | Two list scrolls. I saw the drink in the app. Songil timed out at 58.1 s. |
| 238 | Answered in 41.5 s, but the sheet was already closed. Excluded. |
| 244 | Both runs hit HTTP 429 on the fifth screen decision. |
| 245 | Codex could specify a list title, a direction and a target date. The phone checked those conditions before continuing. A separate initial trial took 56.2 s. |
| 246 | An exact repeat from the same requester can reuse the last verified app choice for up to 15 minutes on the same day. Screens and answers are read again. Codex can authorize up to three additional moves instead of two. |

## Repeat runs

The first 245 trial above is separate. Waits below come from server responses.

| Build | Run | Answer or stopping point | Requested wait |
| --- | ---: | --- | ---: |
| 245 | 1 | 429 interpreting the request | 428 s |
| 245 | 2 | Americano in 51.3 s, 5 calls | — |
| 245 | 3 | 429 interpreting the request | 524 s |
| 246 | 1 | Americano in 42.3 s, 4 calls | — |
| 246 | 2 | 429 during screen analysis at 27.6 s | 500 s |
| 246 | 3 | After the wait, the app hit its own exploration budget at 46.4 s. No answer. | — |

The successful 245 run took three list scrolls. The first 246 run took two. Even with the filter open, the underlying list started at slightly different positions. I can't attribute the full nine seconds to the code change.

The second 246 run skipped the initial model call for app selection. It still hit a limit during screen analysis. The app counts attempted calls. I don't know what the server meters.

## 247

I opened the date filter at the top of the list before each run. On the first try, Songil scrolled three times. On the second, it didn't get as far as closing the filter.

| Run | Sheets closed | List scrolls | Model calls attempted | Outcome |
| --- | ---: | ---: | ---: | --- |
| 1 | 1 | 3 | 4 | 47.4 s · No answer. One call reserved for verification. |
| 2 | 0 | 0 | 2 | 14.0 s · HTTP 429 on the first screen decision. |
| 3 | 1 | 3 | 4 | 48.0 s · Stopped at the same point as run 1. |

**0/3** on the phone. I waited out the 500 seconds the server requested after run 2. Runs 1 and 3 hit a different limit, one I wrote myself. Picking the app used one call, closing the sheet used another, and two more went into scrolling. The phone made the third scroll on an existing instruction. I had saved a call to check the answer, but there was no answer to check.

## What I'd try next

Start with yesterday's order already in view, put the same drink on different dates, then interrupt a scroll with a new sheet. In the last case I'd want to see the phone discard its previous plan.
