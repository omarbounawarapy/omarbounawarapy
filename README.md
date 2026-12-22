<div align="center">

# Omar Bounawara

**python developer for 8 years, or any other language I decide to use that week**

Yes, that's Nightcrawler in the profile picture, and yes, I build crawlers. If you didn't recognise him, congratulations on your social life.

[GitHub](https://github.com/omarbounawarapy) · [LinkedIn](https://www.linkedin.com/in/omar-bounawara-py) · [Email](mailto:omar.bounawara.py@gmail.com)

</div>

## Why I'm not at your favourite company

I was interviewing at Amazon, as a quant, and at defence companies. I stopped, for the good of all three industries.

- **Amazon:** because every answer has to be a story about a time I showed leadership. I'm a backend developer. The last thing I led was a process, and I killed it. The role was in Sydney, and their last email told me to keep track of my application "if" I had completed it, so neither of us is sure. I've been keeping track since August. It hasn't moved
- **Quant:** because one trading company wanted me to do maths for 20 minutes on webcam, with no calculator and no going back to a previous question, which is also how they lose money. Another one rejected me, so I applied again, and two days later I learned there is an 8-month waiting period. I'm the only asset they've ever refused to buy twice in one week
- **Defence:** because the job description says "mission-critical" eleven times and never says what the mission is. They went with other candidates and suggested I follow them on LinkedIn, so that's how I'll find out if there's a war
- **A company in Mexico City:** because they did want a video interview, and my video wouldn't upload. They sent three reminders and a fresh link. Nobody has ever believed in me like that automated email

---

## Works on my machine

### CrawlViz

`research project` A crawler that looks at each link and decides whether it deserves a visit. Its reference run spent 20 minutes reading about Type 2 Diabetes, found 50,828 links and visited 539. No diagnosis.

- A cheap embedding filter screens every page, and the LLM only gets the ones the filter can't decide on, because LLM calls cost money
- Enterprise-grade OpenRouter key rotation with a cooldown on every key, all of it protecting a budget of exactly $0. The evaluated run used a free model
- It reads robots.txt, honours crawl delays, backs off on 429s and adds random jitter so it never knocks twice at once. Impeccable manners, none of which I have ever used
- 13 pipelines share one async event bus and mostly get along
- A live React/D3 graph lets you watch it crawl, which is more fun than it should be
- It got about 40x faster when I let it fetch more than one page at a time
- I defended it as my final-year project, then made about 700 more commits. Nobody asked

[Repo](https://github.com/omarbounawarapy/CrawlViz)

<br>

### French Legal Announcements

`client` France publishes every company sale, bankruptcy and liquidation in an official bulletin called BODACC. Somebody has to read it, so I wrote a pipeline that sorts and scores all of it. It went through a month of real data, 318,962 records, with zero errors. I checked the logs three times.

- Scoring is plain if/else rules, so no model gets to decide which company is in trouble
- 17x faster once it stopped committing to the database after every single row. Everyone knew this but me
- Run it twice on the same input and you get the same answer, which is more than most LLMs can promise

[Demo video](https://drive.google.com/file/d/1pDHOMM-HOdADbsOL1z3_fMRcbcmwycKZ/view)

<br>

### Wasel

`team of 5, in spirit` Reads a customer's chat in Darija, Arabizi or French and predicts whether they will refuse the parcel when the courier shows up. Passes a 476-case evaluation gate. Five of us built it. You know how group projects go.

- An LLM reads the chat and XGBoost does the scoring
- Any reason it gives has to be quoted from the actual chat, so it can't invent a customer's bad attitude
- When every LLM provider is down, it falls back to plain if-statements, which have never had an outage
- The safety classifier never sees the customer's message, so nobody can sweet-talk it
- It has a detector for AI agents that mark unfinished work as done. I relate to the agents
- Built on synthetic data, so no real customer has been accused of anything

[Live demo](https://wasel.runs-on.dev)

<br>

### Invoice Intake

`solo` Turns invoice PDFs into JSON, CSV or Excel. No two companies agree on what an invoice looks like, hence the 209 regression tests.

- Reads invoices laid out as tables and invoices written as paragraphs
- Knows that 1.234,56 and 1,234.56 are the same number
- No OCR, LLM, database or UI, so the same PDF always gives the same output. It does have strong opinions about decimal commas

[Repo](https://github.com/omarbounawarapy/invoice_intake_automation_tool)

<br>

### IR Lab

`from scratch` A small search engine framework that uses only the Python standard library, tested on the CISI collection.

- Boolean and TF-IDF retrieval. No BM25 yet, and the "yet" has been there since July
- Boolean queries go through a hand-written tokenizer, AST builder and RPN evaluator with operator precedence, a full compiler pipeline for a language whose entire vocabulary is AND, OR and NOT. I never took a compilers course, so all of it runs on "mm, yep, this feels right"
- I wrote the significance test myself, since the standard library doesn't ship one
- It refuses to compare two runs that differ in more than one setting, which makes it the most rigorous researcher on the team

[Repo](https://github.com/omarbounawarapy/IR-lab)

---

## Projects I wouldn't show you, because you'd ask why

### GTA 6 Shorts Factory

`retired` Rockstar spent over a decade making GTA 6. I spent 19,000 lines of Python making sure nobody had to watch it for longer than a minute. The factory wrote, narrated, edited and uploaded Arabic Shorts by itself, and got over 600k views in a few days. Then I got bored, which is the one thing I hadn't automated.

- One AI agent writes the Short, and a second one reviews it and sends it back with notes. They have 105 tools between them and still needed a meeting
- The shots are picked with Viterbi, an algorithm from 1967 built for decoding noisy signals. I use it so a video about Lucia's fridge has proper continuity
- To find the good part of a 35-hour stream, it measures screaming, gunfire and how fast chat types 💀 and هههه. Then it rewinds 8 seconds, because chat needs time to process its feelings
- Cuts land on the beat, and the music drops out before the plot twist. See above: fridge
- The narrator can't pronounce "Grand", in a channel about Grand Theft Auto. The code misspells it on purpose and we don't talk about it
- Five kinds of computer vision and audio models shared a laptop with 7.5 GB of RAM. I once ran three heavy jobs together and the laptop chose to reboot. They now wait in line, like at any public office

<br>

### Music Library

`personal, clearly` Spotify has a shuffle button. I have 30,424 songs, 196 playlists and 17,000 lines of Python, and I still skip the first track.

- To decide if a song suits Elden Ring, it checks the mood with a neural network, and looks for trap with guitars in it. You know, the way people normally listen to music
- It also runs TF-IDF between the songs and the plot of the game, because if you are brave enough, everything is information retrieval
- LLM agents read the lyrics of about 5,000 songs and tagged them from a list of 202 themes. Somewhere in a data centre, a language model has formed an opinion about my deathcore
- 236,312 lyric embeddings later, Michael Jackson is in the Scarface playlist
- Every playlist is ordered by tempo, energy and harmonic key, for a dance floor that is me, sitting down
- Songs with no album get investigated through Deezer, MusicBrainz and computer vision on the cover art. If all three fail, the album is named after the song and the case is closed
- A script gets playlists onto my phone by tapping through the app's menus, 45 seconds each, like a very patient ghost. The phone still has the old playlists
- I wrote the answer key myself and it scores 16 out of 31. I'm considering changing my taste, since the code is finished

<br>

### sysdoc

`patient: my laptop` Chrome took 45 seconds to open. A normal person closes some tabs. I opened an inquiry, from firmware to browser history, and published 66 numbered findings. The main suspect was the music project above, so I was also the main suspect.

- Chrome's history was in 15,483 pieces and took 105 seconds to read. A script now checks on it at every login, which is more follow-up care than I've ever had
- Defragmenting the big programs barely helped, so I rewrote them on disk uncompressed. One of them loads about 4x faster, and I have told everyone
- The boot image was 160 MB, mostly firmware for graphics cards I can't afford. It's 54 MB now, and I still can't afford them
- The fix script has a dry run, backups and a quarantine folder. It asked if it could remove 3 packages, I said yes with full confidence, and `dnf` removed 313, including the PDF reader
- My AI assistant is banned from using `find`. It went looking for a font and was gone for 22 minutes
- Boot went from 3 min 21 s to 2 min 12 s. At this rate the work pays for itself in a few years, or I could buy the SSD the report recommends

<br>

### Qwen Coder Serve

`a favour that escalated` I had some NVIDIA Brev credits sitting there and my friend wanted to use Claude Code. I could have sent a link to the pricing page. I rented a 48 GB data centre GPU and put a different model inside Claude Code.

- It serves Qwen3-Coder-Next through llama.cpp, which speaks Anthropic's API well enough that Claude Code never asks questions
- It answers at 10 tokens per second, or 3 once the conversation gets long. You can read along, and make tea
- Claude Code sends about 32,000 tokens of its own instructions before my friend has said hello
- One request at a time. "Reply with OK" once timed out because it was queued behind a longer answer, which is also how my group projects work
- The traffic went from Windows, through Cloudflare, through my laptop, to the GPU. My laptop had to stay on for any of this to work. See above for the condition of my laptop
- `brev stop` doesn't work on that machine, so the choices were deleting everything or burning credits. I forgot it overnight and it ate $50 worth of credits, serving nobody, at full price
- The docs have benchmarks, a security page and a list of pitfalls, for a user base of one

[Repo](https://github.com/omarbounawarapy/qwen-coder-serve)

---

## Code I snuck into other people's repos

The maintainers read it and merged it anyway.

<!-- One <a> per merged PR, 6 per row. Make the badge with scripts/make_badge.sh <slug> "<Name>" <logo> [square or circle:#hex], copy a line, and replace one locked slot with it. Add a locked line to start a new row. -->
<p align="left">
  <a href="https://github.com/scrapy/scrapyd/pull/579"><img src="assets/contributed-to/hall-scrapy.png" width="84" alt="Scrapy, merged" title="Scrapy (scrapyd)" /></a>
  <a href="https://github.com/unclecode/crawl4ai/pull/2327"><img src="assets/contributed-to/hall-crawl4ai.png" width="84" alt="Crawl4AI, merged" title="Crawl4AI" /></a>
  <a href="https://github.com/terrier-org/terrier-core/pull/271"><img src="assets/contributed-to/hall-terrier.png" width="84" alt="Terrier, merged" title="Terrier" /></a>
  <a href="https://github.com/apache/stormcrawler/pull/2244"><img src="assets/contributed-to/hall-stormcrawler.png" width="84" alt="StormCrawler, merged" title="Apache StormCrawler" /></a>
  <img src="assets/contributed-to/hall-empty.png" width="84" alt="" title="Waiting for a maintainer to say yes" />
  <img src="assets/contributed-to/hall-empty.png" width="84" alt="" title="Waiting for a maintainer to say yes" />
</p>

- [scrapy/scrapyd#579](https://github.com/scrapy/scrapyd/pull/579): wrote the docs for running scrapyd as a Linux service, so the next person doesn't have to guess their way through systemd
- [unclecode/crawl4ai#2327](https://github.com/unclecode/crawl4ai/pull/2327): fixed proxy passwords with special characters, for everyone whose password is stronger than `password123`
- [terrier-org/terrier-core#271](https://github.com/terrier-org/terrier-core/pull/271): dug the indexing settings for ten TREC collections out of the Internet Archive after the wiki went offline. Archaeology, with `.properties` files
- [apache/stormcrawler#2244](https://github.com/apache/stormcrawler/pull/2244): punycoded the host in the politeness, partition and robots.txt keys, so `bücher.de` and its punycode twin count as one website

---

## Tools I blame when things break

**Every day**

<p>
  <img src="https://skillicons.dev/icons?i=python" height="36" alt="" title="Python" />
  <img src="https://skillicons.dev/icons?i=fastapi" height="36" alt="" title="FastAPI" />
  <img src="https://skillicons.dev/icons?i=sqlite" height="36" alt="" title="SQLite" />
  <img src="assets/stack/sql.svg" height="36" alt="" title="SQL" />
  <img src="https://skillicons.dev/icons?i=git" height="36" alt="" title="Git" />
  <img src="https://skillicons.dev/icons?i=linux" height="36" alt="" title="Linux" />
  <img src="https://skillicons.dev/icons?i=githubactions" height="36" alt="" title="GitHub Actions" />
  <img src="assets/stack/pytest.svg" height="36" alt="" title="pytest" />
  <br>
  Python · FastAPI · SQLite · SQL · Git · Linux · GitHub Actions · pytest
</p>

**When a project insists**

<p>
  <img src="https://skillicons.dev/icons?i=react" height="36" alt="" title="React" />
  <img src="https://skillicons.dev/icons?i=docker" height="36" alt="" title="Docker" />
  <img src="assets/stack/aiohttp.svg" height="36" alt="" title="aiohttp" />
  <img src="assets/stack/pandas.svg" height="36" alt="" title="Pandas" />
  <img src="assets/stack/spark.svg" height="36" alt="" title="PySpark" />
  <img src="assets/stack/pydantic.svg" height="36" alt="" title="Pydantic" />
  <img src="https://skillicons.dev/icons?i=sklearn" height="36" alt="" title="scikit-learn" />
  <img src="assets/stack/openrouter.svg" height="36" alt="" title="OpenRouter" />
  <br>
  React · Docker · aiohttp · Pandas · PySpark · Pydantic · scikit-learn · OpenRouter
</p>

**Currently losing to**

<p>
  <img src="https://skillicons.dev/icons?i=js" height="36" alt="" title="JavaScript" />
  <img src="https://skillicons.dev/icons?i=tailwind" height="36" alt="" title="Tailwind CSS" />
  <img src="https://skillicons.dev/icons?i=java" height="36" alt="" title="Java" />
  <img src="assets/stack/langchain.svg" height="36" alt="" title="LangChain" />
  <img src="assets/stack/huggingface.svg" height="36" alt="" title="Hugging Face" />
  <br>
  JavaScript · Tailwind CSS · Java · LangChain · Hugging Face
</p>

---

Speaks <img src="https://flagcdn.com/w80/tn.png" width="22" align="top" alt="" /> Arabic, <img src="https://flagcdn.com/w80/fr.png" width="22" align="top" alt="" /> French, <img src="https://flagcdn.com/w80/gb.png" width="22" align="top" alt="" /> English and Python. Dreams in Python, unfortunately.

Computer engineering graduate from ISI, Université de Tunis El Manar. They gave me the diploma, so it's official.
