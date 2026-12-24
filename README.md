<div align="center">

# OmarBounawara.py

**python developer for 8 years, or any other language I decide to use that week**

<a href="https://user-badge.committers.top/tunisia/omarbounawarapy"><img src="https://img.shields.io/badge/dynamic/xml?url=https%3A%2F%2Fuser-badge.committers.top%2Ftunisia%2Fomarbounawarapy.svg&amp;query=substring-before%28%28%2F%2F%2A%5Blocal-name%28%29%3D%27text%27%5D%29%5Blast%28%29%5D%2C%20%27%20%28%27%29&amp;label=committers.top&amp;style=for-the-badge&amp;logo=github&amp;logoColor=d4a72c&amp;labelColor=161b22&amp;color=d4a72c" width="400" alt="committers.top rank in Tunisia" title="Rank in Tunisia by public commits" /></a>

<p>
  <a href="https://github.com/scrapy/scrapyd/pull/579"><img src="assets/contributed-to/logo-scrapy.png" width="56" alt="Scrapy" title="Merged into Scrapy (scrapyd)" /></a>
  <a href="https://github.com/unclecode/crawl4ai/pull/2327"><img src="assets/contributed-to/logo-crawl4ai.png" width="56" alt="Crawl4AI" title="Merged into Crawl4AI" /></a>
  <a href="https://github.com/terrier-org/terrier-core/pull/271"><img src="assets/contributed-to/logo-terrier.png" width="56" alt="Terrier" title="Merged into Terrier" /></a>
  <a href="https://github.com/apache/stormcrawler/pull/2244"><img src="assets/contributed-to/logo-stormcrawler.png" width="56" alt="StormCrawler" title="Merged into Apache StormCrawler" /></a>
</p>

Yes, that's Nightcrawler in the profile picture, and yes, I build crawlers. If you didn't recognise him, congratulations on your social life.

[GitHub](https://github.com/omarbounawarapy) · [LinkedIn](https://www.linkedin.com/in/omar-bounawara-py) · [Email](mailto:omar.bounawara.py@gmail.com)

</div>

## Works on my machine (and probably on yours)

### CrawlViz

`research project` A crawler that decides whether each link deserves a visit. It found 50,828 and visited 539.

- A cheap embedding filter reads every page, and the LLM only gets the hard ones, because LLM calls cost money
- Enterprise-grade OpenRouter key rotation, protecting a budget of exactly $0
- Reads robots.txt, honours crawl delays and backs off on 429s. I have never used any of these manners
- I defended it as my final-year project, then made about 700 more commits. Nobody asked

[Repo](https://github.com/omarbounawarapy/CrawlViz)

<br>

### French Legal Announcements

`client` Sorts and scores every company sale, bankruptcy and liquidation in France's official bulletin.

- 318,962 records, a month of real data, zero errors. I checked the logs three times
- Scoring is plain if/else rules, so no model gets to decide which company is in trouble
- 17x faster once it stopped committing to the database after every row. Everyone knew this but me

[Demo video](https://drive.google.com/file/d/1pDHOMM-HOdADbsOL1z3_fMRcbcmwycKZ/view)

<br>

### Wasel

`team of 5, in spirit` Reads a customer's chat in Darija, Arabizi or French and predicts if they'll refuse the parcel.

- An LLM reads the chat, XGBoost does the scoring, and a 476-case evaluation gate judges them both
- Every reason has to be quoted from the chat, so it can't invent a customer's bad attitude
- When every LLM provider is down, it falls back to if-statements, which have never had an outage

[Live demo](https://wasel.runs-on.dev)

<br>

### Invoice Intake

`solo` Turns invoice PDFs into JSON, CSV or Excel, with 209 regression tests because no two invoices agree.

- Knows that 1.234,56 and 1,234.56 are the same number, and has strong opinions about it
- No OCR, LLM, database or UI, so the same PDF always gives the same output

[Repo](https://github.com/omarbounawarapy/invoice_intake_automation_tool)

<br>

### IR Lab

`from scratch` A small search engine framework that uses only the Python standard library.

- Boolean and TF-IDF retrieval. No BM25 yet, and the "yet" has been there since July
- A full compiler pipeline for a language whose entire vocabulary is AND, OR and NOT
- I never took a compilers course, so all of it runs on "mm, yep, this feels right"
- Refuses to compare runs that differ in more than one setting, so it's the most rigorous researcher here

[Repo](https://github.com/omarbounawarapy/IR-lab)

---

## Projects I wouldn't show you, because you'd ask why

### GTA 6 Shorts Factory

`retired` 19,000 lines of Python that made Arabic Shorts by itself. 600k views in a few days, then I got bored.

- One AI agent writes, another reviews. They have 105 tools between them and still needed a meeting
- Finds the good part of a stream by measuring screaming, gunfire and how fast chat types 💀 and هههه
- The narrator can't pronounce "Grand", in a channel about Grand Theft Auto
- I once ran three heavy jobs together and the laptop chose to reboot

<br>

### Music Library

`personal, clearly` 30,424 songs, 196 playlists, 17,000 lines of Python, and I still skip the first track.

- Matches songs to game plots with TF-IDF, because if you are brave enough, everything is information retrieval
- 236,312 lyric embeddings later, Michael Jackson is in the Scarface playlist
- I wrote the matcher's answer key myself and it scores 16 out of 31
- A script taps through my phone's menus to sync playlists. The phone still has the old playlists

<br>

### sysdoc

`patient: my laptop` Chrome took 45 seconds to open, so I published 66 findings. The main suspect was my music project.

- I agreed to remove 3 packages and `dnf` removed 313, including the PDF reader
- My AI assistant is banned from using `find`. It went looking for a font and was gone for 22 minutes
- Boot went from 3 min 21 s to 2 min 12 s. The report recommends buying an SSD

<br>

### Qwen Coder Serve

`a favour that escalated` I had some NVIDIA Brev credits sitting there and my friend wanted to use Claude Code.

- So I rented a 48 GB data centre GPU and put a different model inside Claude Code
- It answers at 10 tokens per second, or 3 in a long conversation. You can read along, and make tea
- All the traffic went through my laptop. See above for its condition
- I forgot it overnight and it ate $50 worth of credits, serving nobody, at full price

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

- [scrapy/scrapyd#579](https://github.com/scrapy/scrapyd/pull/579): docs for running scrapyd as a Linux service, so you don't have to guess your way through systemd
- [unclecode/crawl4ai#2327](https://github.com/unclecode/crawl4ai/pull/2327): fixed proxy passwords with special characters, for people who outgrew `password123`
- [terrier-org/terrier-core#271](https://github.com/terrier-org/terrier-core/pull/271): dug lost TREC indexing settings out of the Internet Archive. Archaeology, with `.properties` files
- [apache/stormcrawler#2244](https://github.com/apache/stormcrawler/pull/2244): made `bücher.de` and its punycode twin count as one website

---

## Tools I blame when things break

**Every day**

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&amp;logo=sqlite&amp;logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/SQL-336791?style=flat-square" alt="SQL" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&amp;logo=git&amp;logoColor=white" alt="Git" />
  <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&amp;logo=linux&amp;logoColor=black" alt="Linux" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&amp;logo=githubactions&amp;logoColor=white" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&amp;logo=pytest&amp;logoColor=white" alt="pytest" />
</p>

**When a project insists**

<p>
  <img src="https://img.shields.io/badge/React-20232A?style=flat-square&amp;logo=react&amp;logoColor=61DAFB" alt="React" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/aiohttp-2C5BB4?style=flat-square&amp;logo=aiohttp&amp;logoColor=white" alt="aiohttp" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&amp;logo=pandas&amp;logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&amp;logo=apachespark&amp;logoColor=white" alt="PySpark" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&amp;logo=pydantic&amp;logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&amp;logo=scikitlearn&amp;logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/OpenRouter-6566F1?style=flat-square&amp;logo=openrouter&amp;logoColor=white" alt="OpenRouter" />
</p>

**Currently losing to**

<p>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&amp;logo=javascript&amp;logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Tailwind%20CSS-06B6D4?style=flat-square&amp;logo=tailwindcss&amp;logoColor=white" alt="Tailwind CSS" />
  <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&amp;logo=openjdk&amp;logoColor=white" alt="Java" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&amp;logo=langchain&amp;logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=black" alt="Hugging Face" />
</p>

---

## Days I went outside

<p align="center">
  <a href="https://github.com/omarbounawarapy"><img src="https://streak-stats.demolab.com?user=omarbounawarapy&amp;theme=github-dark&amp;hide_border=true" width="495" alt="Total GitHub contributions, current streak and longest streak" /></a>
</p>

---

The Tunisian starter pack: <img src="https://flagcdn.com/w80/tn.png" width="22" align="top" alt="" /> Arabic, <img src="https://flagcdn.com/w80/fr.png" width="22" align="top" alt="" /> French and <img src="https://flagcdn.com/w80/gb.png" width="22" align="top" alt="" /> English.

Computer engineering graduate from ISI, Université de Tunis El Manar. I haven't gone to pick up the diploma yet.

---

## Why I'm not at your favourite company

I was interviewing at Amazon, as a quant, and at defence companies. I stopped, for the good of all three industries.

- **Amazon:** the test is on HackerRank with Node, not Codeforces with C++, so I didn't do it
- **Quant:** they wanted 20 minutes of maths on webcam with no calculator, which is also how they lose money
- **Defence:** the job description says "mission-critical" eleven times and never says what the mission is
