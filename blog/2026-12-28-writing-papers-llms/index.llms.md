# What might a high-quality paper look like in a world of LLMs?

research papers

using large language models

opinion

Ideas for how paper writing could change because of LLMs

Author

Austin Tripp

Published

2026-12-28

- ⛅ Medium confidence: I like all these ideas but am not completely convinced on any of them. I’m essentially just throwing out ideas into the broader conversation.
- ✍️ Entirely human: Certified organic™: no AI assistance was used.
- 🔧 Moderate effort: Spent about a half day writing this. Ideally I’d polish this more but I needed to move on to other things.
- 🧩 Medium originality
- 🌱 New: Published within the last 60 days.

I [wrote recently](../../blog/2026-12-08-reading-papers-llms/) that feeding a paper into an LLM and asking for a summary or answers to specific questions is usually better than skimming it. If you accept this view I think it massively changes what a high-quality paper will look like. This post is my attempt to explain what this might look like.

[Section 1](#sec-setup) explains some assumptions behind this post; feel free to jump to [Section 2](#sec-ideas) for the ideas themselves.

## 1 Thought experiment setup

For this thought experiment, I first set aside the possibility of superintelligence and assumed that the research world looks normal in the future, except that we have LLMs that look like today’s LLMs.[^1] Then, I made the following assumptions:

1.  Scientists write papers to clearly communicate their ideas and results.
2.  Scientists all have access to LLMs and use them to help read/understand papers, and think that it often makes sense to use them as a supplement or complement to reading the paper end to end.
3.  Scientists know and openly acknowledge that everybody thinks this way.

Running with these assumptions and trying to imagine an equilibrium that scientists are generally happy with, I conclude that a well-written paper will *help* the reader to choose what to read themselves and what to read with LLM assistance, *and* be legible to the LLM should the reader choose to read with LLM assistance.

The proposals below are about how to effectively do this.

> **NOTE:**
>
> There are definitely problems. Scientists unfortunately *do not* always try to write articles to clearly communicate ideas and results,[^2] although I expect no scientist would publicly oppose this ideal. There are also some disciplines in academia which seem to be flirting with the idea of “AI supports lazy thinking and we shouldn’t use it”, and if this becomes the norm it might push scientists to pretend that their colleagues are not all using AI (breaking assumption 3). But I suspect that *most* scientists will try to write clear papers, *most* scientists will use LLMs, and *most* scientists will assume their colleagues are also doing this.

> **NOTE:**
>
> By “equilibrium”, I am imagining a quasi game-theoretic setup with many players (the scientists) that have reading strategies and writing strategies, they pay costs to read papers and get rewards for learning interesting things from papers.
>
> With paper writing as it is now, I think the strategy “sometimes read the paper but more often get an LLM summary” is far better than no LLM use at all.[^3] Readers following this strategy will appreciate papers that make this process easy (lowering the cost they pay to read), incentivizing the writing of such papers. The more that papers are written to make this process easy, the more that readers will be incentivized to read papers in this mixed way. No author or reader is rewarded for deviating from this strategy, so it forms a kind of equilibrium.

## 2 Paper writing ideas

Here are my ideas. Note they are not mutually exclusive, and are roughly in order from least controversial to most controversial.

### 2.1 Make a plain-text version of the paper easily accessible

LLMs have a bunch of machinery to read PDFs, but PDF to text conversion is fundamentally hard (e.g. tables / figures often get scrambled or misinterpreted). This hassle can be entirely avoided by making a plain text version of the paper easily accessible.

Currently I’ve only seen arXiv do this (where the raw `.tex` source is available for download). Most journals just offer a PDF for download or an interactive HTML reading page. A “download plain text version” button for every publisher would remove a lot of friction for readers, and allow cheaper LLMs without advanced PDF parsing features to be used.

### 2.2 Write shorter papers with a longer appendices

A common use of LLMs for paper reading is to get a condensed version of the paper (eg the main takeaways, the key results, or an explanation of the question the paper is answering). The more that readers want this, the more it makes sense for the main text of the paper to *be this condensed version*, with the “full paper” becoming something like an appendix.

Appendices are normally difficult to read because they don’t have a linear narrative structure, which is what I think prevents appendices from growing too long as things currently are. However, LLMs make retrieving content from long appendices substantially easier, thereby making them more accessible to readers.

> **NOTE:**
>
> I tried to write my [recent `fpsketch` paper](https://arxiv.org/abs/2612.15163) in this way. It is ~6 pages of main text with 40 pages of references and appendices. The appendices contain:
>
> - Long, very precise statements of the `fpsketch` algorithm.
> - Formal statements of theorems that are just casually stated in 1 line in the main text.
> - ~6 pages going through related work in detail and comparing them point by point with `fpsketch`.
>
> Normally I would have put a longer description of the related work and the theorems in the main text, even though users who just want to understand what this python package does probably won’t care about these details. Instead, I mentioned them briefly in the main text and pointed readers to the appendices. Super interested readers can read the appendices directly, and readers who want more details than the main text but less than the full appendix can use an LLM to curate what they want to read.

### 2.3 Include more speculation, comments, or answers to potential questions

Specifically I’m imagining including an “FAQ” section in the appendix to answer miscellaneous questions that readers might have, which aren’t naturally answered in the course of the paper’s main narrative. If readers might upload a paper and ask a question like “what’s the argument for using this paper’s algorithm”, a direct answer to that question in the paper would be helpful for the LLM to refer to instead of generating its own response.

> **NOTE:**
>
> I tried this in my [recent `fpsketch` paper](https://arxiv.org/abs/2612.15163), in Appendix E.3.[^4] I preemptively answered 3 categories of questions that didn’t feel natural to answer in the main text:
>
> 1.  Motivation / novelty: what’s wrong with previous methods for Tanimoto similarity, and why should I want to use Tanimoto similarity in the first place?
> 2.  Practical usage: things like “how do I choose the embedding dimension”.
> 3.  Results / extensions: things like “how would I combine it with other methods in a larger workflow”.
>
> I figured these would be the main questions that reviewers or users would have. Even if they were answered *indirectly* in the paper, I thought a direct answer would help.

### 2.4 State explicitly who the audience is

Papers are usually written with a particular audience in mind, typically determined by the publication venue. This determines what papers explain explicitly and what they assume the reader already knows (example[^5]). A large part of the value for LLM-assisted paper reading is knowing if you are *not* the paper’s target audience, in which case you’re probably better off getting the LLM’s summary. My proposal is to include an explicit paragraph about who the audience is to make it easier for readers to judge whether they are the audience. For example:

> We’ve written this paper assuming undergraduate linear algebra knowledge, familiarity with graph neural networks, and how molecules can be represented as graphs.

I’m not sure why we don’t see this more already- my guess is that most journals have a pretty clear conception of who their audience is, or perhaps it is just seen as distasteful to say explicitly who you are writing for (since it’s basically the same as saying who you are *not* writing for). In any case, as interdisciplinary work becomes more common I think such statements will be more and more useful.

### 2.5 Papers with a branched or non-linear structure

Building on the idea above, what about a different intended audience for different sections of the paper? This could enable anything from a simple “skip this section if you already know about X” to a full “choose your own adventure” paper with different paths for different readers.

For example, imagine a paper like the following:

    > - §1: Start ... GOTO §2 or §3
    > - §2: intro for computer scientists ... GOTO §4.2
    > - §3: intro for chemists ... GOTO §4.1
    > - §4: methods
    >     - §4.1: high-level
    >     - §4.2: detailed methods
    >     - ... GOTO §5 or Appendix X
    > - §5: experiments
    > - [...]

While this might seem like a confusing and difficult structure, arguably it’s better to have something accessible to multiple audiences with a bit of jumping around than something fully accessible to one audience but very inaccessible to another audience.

### 2.6 Sections only written for LLMs

Building again on the idea of explicitly stating an audience: could there be sections where the intended audience is an LLM? These could be sections that are text-heavy, poorly explained, or otherwise difficult for a person to read.

I think that one should never *aim* to include these in a paper, but since people often do rushed work and write poorly I think it would at least be better for this low-quality work to be labelled as such so people don’t spend unnecessary time on it.

## 3 *Should* we change papers for LLMs?

An alternative view I suspect that many academics hold is that we shouldn’t re-format papers to be less understandable to unaided humans, since the point of a paper is human understanding. I don’t totally reject this view, but I have three counter-points:

1.  To the extent that people are already using LLMs to help read papers I think we’ve already failed to make papers understandable by unaided humans.
2.  Papers are written for a particular audience, and even a well-written paper will probably not be understandable by people outside that audience.
3.  Time is finite and there are many papers, so people need to choose between reading fewer papers in more detail or reading more papers in less detail. The latter choice may often be the correct one, and LLMs are a useful tool for this, and we shouldn’t intentionally hinder readers from using this tool.

## 4 Conclusions

I wrote this post to propose some ideas without necessarily fully endorsing them. At the moment, the ideas I most strongly endorse are:

1.  Making a plain-text version available.
2.  Putting more details in appendices.
3.  Proactively answering questions in appendices.

These feel like they leverage LLMs to enhance the LLM-assisted reading experience, without fundamentally changing what a paper is or detracting much from the non-LLM assisted reading experience.

However, as I alluded to in [my previous blog post](../../blog/2026-12-17-ai-safety/), I’m not convinced that human understanding will drive scientific discovery in the future, possibly making papers a lot less relevant. So, at least for the next little while, writing papers will (probably) not be my priority.

## Footnotes

## Citation

BibTeX citation:

``` quarto-appendix-bibtex
@online{tripp2026,
  author = {Tripp, Austin},
  title = {What Might a High-Quality Paper Look Like in a World of
    {LLMs?}},
  date = {2026-12-28},
  url = {https://austintripp.ca/blog/2026-12-28-writing-papers-llms/},
  langid = {en}
}
```

For attribution, please cite this work as:

Tripp, Austin. 2026. “What Might a High-Quality Paper Look Like in a World of LLMs?” December 28. <https://austintripp.ca/blog/2026-12-28-writing-papers-llms/>.

[^1]: This is not because I don’t believe in superintelligence coming- it’s because superintelligence probably means that humans have no role in science anymore, and in that world I imagine academic papers won’t have much of a purpose. That being said, even with current AI it feels childish to predict that the world will still look “normal” in 10 years. However, this line of thinking basically derails this thought experiment before it can start, so for the purposes of this post let’s just suspend our disbelief and just imagine a normal world where people use more advanced AI to read and write papers.

[^2]: “Publish or perish” means academics feel pressure to write papers even if they don’t have much to say. In this circumstance, dressing up their simple idea with complex language and excessive formalism probably helps them get published.

[^3]: A future with only LLMs and no direct reading of papers seems plausible, but if that’s the case I doubt scientists will continue trying to write papers (instead maybe just writing notes for LLMs), so a future where papers exist is probably also a future where people actually read papers at least sometimes.

[^4]: of v1 of the paper (in case I update it later on).

[^5]: For example, at NeurIPS papers assume readers are familiar with basic linear algebra, so statements like “let $W\in\mathbb{R}^{n\times
    m}$ be a layer of neural network weights” would be acceptable in the introduction of a paper, while the same content published in a medical journal would presumably require a longer explanation of what a matrix is and what a neural network is.
