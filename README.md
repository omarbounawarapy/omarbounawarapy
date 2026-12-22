<div align="center">

# Omar Bounawara

**python developer for 8 years, or any other language I decide to use that week**

Yes, that's Nightcrawler in the profile picture, and yes, I build crawlers. If you didn't recognise him, congratulations on your social life.

[GitHub](https://github.com/omarbounawarapy) · [LinkedIn](https://www.linkedin.com/in/omar-bounawara-py) · [Email](mailto:omar.bounawara.py@gmail.com)

</div>

## Why I'm not at your favourite company

I was interviewing at Amazon, as a quant, and at defence companies. I stopped, for the good of all three industries.

- **Amazon:** because every answer has to be a story about a time I showed leadership. The last thing I led was a process, and I killed it. Their last email told me to keep track of my application "if" I had completed it, so neither of us is sure
- **Quant:** because one trading company rejected me, so I applied again, and two days later I learned there is an 8-month waiting period. I'm the only asset they've ever refused to buy twice in one week
- **Defence:** because they went with other candidates and suggested I follow them on LinkedIn, so that's how I'll find out if there's a war
- **A company in Mexico City:** because my video interview wouldn't upload. They sent three reminders and a fresh link. Nobody has ever believed in me like that automated email

---

## Works on my machine

### CrawlViz

`research project` A crawler that looks at each link and decides whether it deserves a visit. Its reference run spent 20 minutes reading about Type 2 Diabetes, found 50,828 links and visited 539. No diagnosis.

- A cheap embedding filter screens every page, and the LLM only gets the ones the filter can't decide on, because LLM calls cost money
- Enterprise-grade OpenRouter key rotation with a cooldown on every key, all of it protecting a budget of exactly $0. The evaluated run used a free model
- It reads robots.txt, honours crawl delays, backs off on 429s and adds random jitter so it never knocks twice at once. Impeccable manners, none of which I have ever used
- I defended it as my final-year project, then made about 700 more commits. Nobody asked

[Repo](https://github.com/omarbounawarapy/CrawlViz)

<br>

### French Legal Announcements

`client` France publishes every company sale, bankruptcy and liquidation in an official bulletin called BODACC. Somebody has to read it, so I wrote a pipeline that sorts and scores all of it. It went through a month of real data, 318,962 records, with zero errors. I checked the logs three times.

- Scoring is plain if/else rules, so no model gets to decide which company is in trouble
- 17x faster once it stopped committing to the database after every single row. Everyone knew this but me

[Demo video](https://drive.google.com/file/d/1pDHOMM-HOdADbsOL1z3_fMRcbcmwycKZ/view)

<br>

### Wasel

`team of 5, in spirit` Reads a customer's chat in Darija, Arabizi or French and predicts whether they will refuse the parcel when the courier shows up. Passes a 476-case evaluation gate. Five of us built it. You know how group projects go.

- An LLM reads the chat and XGBoost does the scoring
- Any reason it gives has to be quoted from the actual chat, so it can't invent a customer's bad attitude
- When every LLM provider is down, it falls back to plain if-statements, which have never had an outage

[Live demo](https://wasel.runs-on.dev)

<br>

### Invoice Intake

`solo` Turns invoice PDFs into JSON, CSV or Excel. No two companies agree on what an invoice looks like, hence the 209 regression tests.

- Knows that 1.234,56 and 1,234.56 are the same number
- No OCR, LLM, database or UI, so the same PDF always gives the same output. It does have strong opinions about decimal commas

[Repo](https://github.com/omarbounawarapy/invoice_intake_automation_tool)

<br>

### IR Lab

`from scratch` A small search engine framework that uses only the Python standard library, tested on the CISI collection.

- Boolean and TF-IDF retrieval. No BM25 yet, and the "yet" has been there since July
- Boolean queries go through a hand-written tokenizer, AST builder and RPN evaluator with operator precedence, a full compiler pipeline for a language whose entire vocabulary is AND, OR and NOT. I never took a compilers course, so all of it runs on "mm, yep, this feels right"
- It refuses to compare two runs that differ in more than one setting, which makes it the most rigorous researcher on the team

[Repo](https://github.com/omarbounawarapy/IR-lab)

---

## Projects I wouldn't show you, because you'd ask why

### GTA 6 Shorts Factory

`retired` Rockstar spent over a decade making GTA 6. I spent 19,000 lines of Python making sure nobody had to watch it for longer than a minute. The factory wrote, narrated, edited and uploaded Arabic Shorts by itself, and got over 600k views in a few days. Then I got bored, which is the one thing I hadn't automated.

- One AI agent writes the Short, and a second one reviews it and sends it back with notes. They have 105 tools between them and still needed a meeting
- To find the good part of a 35-hour stream, it measures screaming, gunfire and how fast chat types 💀 and هههه. Then it rewinds 8 seconds, because chat needs time to process its feelings
- The narrator can't pronounce "Grand", in a channel about Grand Theft Auto. The code misspells it on purpose and we don't talk about it
- Five kinds of computer vision and audio models shared a laptop with 7.5 GB of RAM. I once ran three heavy jobs together and the laptop chose to reboot

<br>

### Music Library

`personal, clearly` Spotify has a shuffle button. I have 30,424 songs, 196 playlists and 17,000 lines of Python, and I still skip the first track.

- To pick songs for a game's playlist, it runs TF-IDF between them and the plot, because if you are brave enough, everything is information retrieval
- 236,312 lyric embeddings later, Michael Jackson is in the Scarface playlist
- A script gets playlists onto my phone by tapping through the app's menus, 45 seconds each. The phone still has the old playlists
- I wrote the matcher's answer key myself and it scores 16 out of 31. I'm considering changing my taste, since the code is finished

<br>

### sysdoc

`patient: my laptop` Chrome took 45 seconds to open. A normal person closes some tabs. I opened an inquiry, from firmware to browser history, and published 66 numbered findings. The main suspect was the music project above, so I was also the main suspect.

- The fix script has a dry run, backups and a quarantine folder. It asked if it could remove 3 packages, I said yes with full confidence, and `dnf` removed 313, including the PDF reader
- My AI assistant is banned from using `find`. It went looking for a font and was gone for 22 minutes
- Boot went from 3 min 21 s to 2 min 12 s. At this rate the work pays for itself in a few years, or I could buy the SSD the report recommends

<br>

### Qwen Coder Serve

`a favour that escalated` I had some NVIDIA Brev credits sitting there and my friend wanted to use Claude Code. I could have sent a link to the pricing page. I rented a 48 GB data centre GPU and put a different model inside Claude Code.

- It answers at 10 tokens per second, or 3 once the conversation gets long. You can read along, and make tea
- The traffic went from Windows, through Cloudflare, through my laptop, to the GPU. My laptop had to stay on for any of this to work. See above for its condition
- `brev stop` doesn't work on that machine, so the choices were deleting everything or burning credits. I forgot it overnight and it ate $50 worth of credits, serving nobody, at full price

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
