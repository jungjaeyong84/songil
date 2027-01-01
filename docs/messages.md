# Why did Songil say I had unread texts?

[Songil](../README.md) · [한국어](messages.ko.md)

I opened Messages on my Mac to see what I’d missed. The unread list was empty. I asked Songil again. It still said I had unread texts.

I’d made a bad assumption about the rows I was counting. A row could look unread even when it didn’t represent a message. I fixed the count and had my iPhone ask the Mac again. This time Songil’s answer matched the screen. Zero unread conversations.

That settled the empty inbox case. I still wanted to know what would happen if a text came in while Songil was busy.

## I dropped the acknowledgment

I ran this part on an iPhone and a Mac. While Songil was working on something else, I gave it one synthetic text. I simulated losing the acknowledgment so the same message would arrive again. The message appeared once in the synced chat.

I haven’t tried this with a real incoming text yet. Replies are still in development, and I haven’t sent one through Songil.

## What if I really did say it twice?

Try the [offline example](../messages.py) from the repository root with Python 3.9 or later. It uses invented rows and message IDs. It doesn’t open Messages or run the app.

```sh
python3 messages.py
```

```text
Unread rows: 1
Unread conversations: 0
A  On my way.  → added
A  On my way.  → skipped
B  On my way.  → added
Chat entries: 2
```

The only row marked unread in the first example is a divider. In the second, A arrives twice. B has exactly the same words, but someone typed them again. If you only compare the words, you’ll throw away B too.

Try changing B to A in `messages.py` and run it again. You should see just one entry.
