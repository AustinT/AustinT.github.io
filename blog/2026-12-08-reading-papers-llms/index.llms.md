# Reading papers with LLMs: this is the way

research papers

using large language models

Feeding papers into LLMs and asking questions is usually better than reading papers.

Author

Austin Tripp

Published

2026-12-08

- ☀️ High confidence: My own personal experience
- ✍️ Entirely human: Writing is all me (wrote with no internet access)
- ✏️ Quick post: Wrote quickly in ~30min
- 🪞 Low originality: My experience probably matches that of many others. I’m just writing it down.
- 🌱 New: Published within the last 60 days.

I’ve always had a difficult time keeping up with the literature in ML: there are so many cool papers coming out that always get added to my very long reading list, plus many topics I’d like to read up on given the time. Since ~2024 I’ve struggled to cap my reading list at 60 papers, and never managed to get it below 50.

However, in the past couple of weeks I’ve made a concerted effort to use LLMs to get the gist of papers more quickly.[^1] It’s shockingly effective! Two weeks ago I got my reading list down to 25 papers, and I think I could plausibly get it to below 10 by the end of the year.[^2]

My technique for this is nothing too sophisticated: I made a Claude project for my papers with a bit of context on my research background + interests, then ask “what are the key takeaways from this paper” (or something similar). Claude usually responds with:

- A concise statement of what the proposed ML method actually is (often explained better than the authors do, or at least it is explained at an appropriate level of detail).
- How it compares with other papers (often better than the paper’s own related work section, since papers don’t usually describe themselves as “a minor variation of method X” even if that’s basically what they are).
- The main experimental results (or just a short description of them).

All of this takes \<5m of time for Claude to produce and 5-10 minutes for me to read. I can ask follow-up questions, read the actual paper if I’m so inclined, or just file the paper away after reading the summary. In most cases I think this is actually *better* than reading the original paper, for the simple sad reasons that:

1.  Most papers are not well-written.
2.  Even papers that are well-written are not necessarily well-written for *me* (e.g. they may be written for too high or too low of a math background)
3.  LLMs are much more efficient than any human at finding answers to specific questions in a paper (e.g. is parameter $\theta$ assumed to be $\geq$ or simply $>0$).

It’s especially useful for papers outside my core expertise, which are *much* harder to read (eg lots of unfamiliar jargon).

If you are still reading papers “the old-fashioned way”, I highly encourage you to try this out!

## Footnotes

[^1]: This is a great way to use up remaining quota on Claude subscriptions!

[^2]: This isn’t just reading 15 papers, it’s a *net* reduction of 15 papers, meaning reading 15 papers + the number of papers I choose to add to my reading list. Maybe this will look more like 30 papers, avg 1 per day.
