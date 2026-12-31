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
| 250 | If Codex itself chooses to scroll, seeing the target date on the starting screen no longer cancels the follow-up moves. After each move, the phone still stops as soon as the date appears. |
| 251 | On the same screen, Songil can reuse its previous conditional scroll decision. The model reads the drink fresh each time, and the phone checks the on-screen positions of the date and drink. An independent model check runs only if those positions are ambiguous. |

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

## 248 and 249

| Build | Run | Stopping point | Requested wait |
| --- | ---: | --- | ---: |
| 248 | 1 | 18.3 s · HTTP 429 | 145 s |
| 248 | 2 | 43.0 s · Stopped on a screen change | — |
| 249 | 1 | 20.4 s · Stopped by the app's privacy check | — |
| 249 | 2 | 33.3 s · HTTP 429 | 517 s |

**0/2** on each build.

## 250

Every run started with the date filter open. The gap is measured from one start to the next.

| Run | Since previous start | Sheets closed | List scrolls | Model calls attempted | Outcome |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | — | 1 | 1 | 5 | Americano in 43.4 s |
| 2 | 1 min 25 s | 0 | 0 | 1 | 10.7 s · HTTP 429 before any screen action |
| 3 | 8 min 44 s | 1 | 3 | 4 | Americano in 49.1 s |
| 4 | 10 min 17 s | 1 | 3 | 4 | Americano in 50.2 s |
| 5 | 10 min 14 s | 1 | 3 | 4 | Americano in 51.1 s |

**4/5** on the phone, all four under 60 seconds. The immediate repeat failed, so this is not three back-to-back passes. Runs 3 to 5 passed with longer gaps between starts. I waited as long as the server asked. I still don't know what it meters.

I used a physical iPhone connected by cable and checked for 5G at the start and finish. Runs 3 to 5 reused the earlier interpretation of the request.

This is one task on one phone. All four answers passed the app's separate verification step, but nobody compared them with the screen by hand. The privacy stop from 249 didn't come back. I haven't fixed its cause.

## 251

The first set answered Americano in 40.0, 31.5 and 29.4 seconds. The list didn't scroll in any of them, so none meet the pass criteria. Excluded.

I revised 251 and ran the same request three times in a row, with the date filter open at each start. Between runs I only read the result and restored the starting screen. There was no wait for a rate limit.

| Run | Since previous start | Sheets closed | List scrolls | Model calls attempted | Outcome |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | — | 1 | 1 | 2 | Americano in 35.6 s |
| 2 | 63 s | 1 | 1 | 1 | Americano in 32.4 s |
| 3 | 57 s | 1 | 1 | 1 | Americano in 33.7 s |

**3/3** on the phone, back to back, with no new HTTP 429. In every run the model read the answer once, fresh, and the phone checked the on-screen positions of the date and drink. All three, including the first, skipped the second model check. Run 1's two calls were one scroll decision and one answer reading. Runs 2 and 3 reused the earlier conditional scroll decision on the same screen and made one call each, for the answer.

I used a physical iPhone connected by cable and checked for 5G at the start and finish.

What this doesn't show:

- The list didn't have far to go. Part of the menu text was already visible near the bottom once the sheet closed. The scroll was there to check the cut-off row.
- Both orders were the same drink. Telling different drinks apart is untested.
- Three runs without a 429 don't explain the earlier ones. I still don't know what the server meters or where the limit is.

## 252

New goal: three consecutive answers, each within 30 seconds. Results up to 251 were judged against 60 seconds and stay as they are.

| Run | Total | Model | Screen reading | App switching | Model calls | Sheet closed | List moved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30.1 s | 6.5 s | 8.0 s | 6.2 s | 2 | 1/1 | 1/1 |
| 2 | 27.1 s | 4.1 s | 7.5 s | 6.2 s | 1 | 1/1 | 1/1 |
| 3 | 26.2 s | 3.2 s | 7.4 s | 6.2 s | 1 | 1/1 | 1/1 |

**2/3** within 30 seconds. Run 1 took 0.1 seconds too long, so the three-in-a-row goal isn't met. All three were under 60 seconds and gave the same coffee as the answer.

These were run directly on the phone, without a Mac. The numbers come from the result screens. The 27.1-second run appeared in two overlapping screenshots, so I counted it once.

What the screens don't settle:

- The answers weren't compared separately with the original order.
- No HTTP 429 was visible. The internal logs weren't checked.
- 5G is shown only at the start and finish, not in between.
- The gaps between runs and whether a cable was attached can't be verified.

## What I'd try next

Start with yesterday's order already in view, put the same drink on different dates, then interrupt a scroll with a new sheet. In the last case I'd want to see the phone discard its previous plan.

## The rewrite

December 31, 2026. A new app, one run per task, on an iPhone running iOS 27.4 over Wi-Fi. Requests were sent from a Mac over a cable; the screen reading and tapping ran on the phone. These runs aren't comparable with the coffee test above: the date filter wasn't opened first.

- **It quit after 30 seconds.** A UI test runner opened from its icon has to leave the foreground once before the test can start. Otherwise XCTest gives up with `Failed to background test runner within 30.0s`. The app now steps back once by itself and returns.
- **It waited for itself.** Bringing the runner back with `XCUIApplication.activate()` hung, because XCTest was waiting for that same app to become idle. The app now asks iOS to open it instead.
- **Codex reported a usage limit** on four tasks in a row. A small question went through shortly afterwards. The app now waits and asks again, up to three times. The four tasks were rerun, and those are the times in the README.
- **Coupang Eats failed twice.** The first run was cut off at 150 s. The second, with each step logged, alternated between Orders and Back until it ran out of steps at 144.7 s.
- **Then it passed, once.** With unnamed buttons listed, it closed the ad, opened past orders and answered in 35.8 s. About 7 s of that went on two rejected answers: the proof it quoted spanned several lines, and the check only accepted one.

### After midnight, on 5G

Wi-Fi off, cable still attached for sending requests.

- **Coffee lookup:** 8.6 s. The order was already open on screen, so this isn't comparable with the 41.0 s run.
- **Coffee reorder:** Songil went back, found yesterday's order and pressed the reorder button. The shop was closed. It said so at 38.0 s.
- **Burger reorder:** no run reached the payment screen. The ad fooled it again, one app's moving banners made XCTest wait up to a minute per step, one failed touch ended the whole test, and Codex was limited or slow. The furthest run pressed the reorder button in Coupang Eats after about 22 s, then the app quit.
- **What changed:** Songil compares the accessibility tree with a picture of the screen and tells Codex which buttons can't actually be seen. It no longer uses a word list to spot payment buttons. Codex judges that from the screen, and I still confirm before money is spent.
