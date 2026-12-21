<div align="center">

# Omar Bounawara

**writes python &nbsp;·&nbsp; feeds it real data &nbsp;·&nbsp; watches what breaks**

I make backend things and data pipelines, then throw the messiest data I can find at them to see who cries first. Usually it's me.

[GitHub](https://github.com/omarbounawarapy) · [LinkedIn](https://www.linkedin.com/in/omar-bounawara-py) · [Email](mailto:omar.bounawara.py@gmail.com)

</div>

## Stuff I made instead of sleeping

### CrawlViz

`research project` A crawler with trust issues. It decides which links are worth clicking, and on one run it ignored 50,289 of 50,828 of them. Very picky.

- Cheap embedding filter first, the expensive LLM only gets called when things are confusing
- 13 pipelines yelling at each other over one async event bus
- A live React/D3 graph so you can watch it wander around the internet
- About 40x faster once I stopped making it fetch pages one at a time like a polite grandma

[Repo](https://github.com/omarbounawarapy/CrawlViz)

<br>

### GAAPWise

`client` Reads French legal announcements (BODACC) so nobody else has to. It chewed through a month of real data, 318,962 records, and threw zero errors, which I am still a bit suspicious of.

- Plain rules do the scoring, no ML deciding anyone's fate
- 17x faster after I stopped committing to the database after every single row
- Same input, same answer, every time. Boring on purpose

[Demo video](https://drive.google.com/file/d/1pDHOMM-HOdADbsOL1z3_fMRcbcmwycKZ/view)

<br>

### Wasel

`team of 5` Guesses whether a cash-on-delivery customer is about to ghost the delivery guy, just from their chat in Darija, Arabizi or French. Passes a 476-case evaluation gate.

- The LLM reads the chat, XGBoost does the math, everyone stays in their lane
- Every reason it quotes is checked against the actual chat, no making stuff up
- Keeps working when an LLM provider decides to take a nap
- Prototype on synthetic data, no real customers were judged

[Live demo](https://wasel.runs-on.dev)

<br>

### Invoice Intake

`solo` Takes cursed invoice PDFs and turns them into clean JSON, CSV or Excel. Guarded by 209 regression tests, one for every invoice that hurt me.

- Works whether the invoice is a nice table or a wall of text
- Knows that 1.234,56 and 1,234.56 are the same number, unlike some people
- No OCR, no LLM, no vibes. Fully deterministic

[Repo](https://github.com/omarbounawarapy/invoice_intake_automation_tool)

<br>

### IR Lab

`from scratch` A tiny search engine built with only the standard library, because pip install felt like cheating. Tested on the CISI collection.

- Boolean and TF-IDF retrieval
- Wrote the significance test by hand, yes really
- Flat out refuses to compare two runs that changed more than one setting. It has standards

[Repo](https://github.com/omarbounawarapy/IR-lab)

---

## Code I snuck into other people's repos

<!-- One <a> per merged PR, 6 per row. Make the badge with scripts/make_badge.sh <slug> "<Name>" <logo> [square or circle:#hex], copy a line, and replace one locked slot with it. Add a locked line to start a new row. -->
<p align="left">
  <a href="https://github.com/scrapy/scrapyd/pull/579"><img src="assets/contributed-to/hall-scrapy.png" width="84" alt="Scrapy, merged" title="Scrapy (scrapyd)" /></a>
  <a href="https://github.com/unclecode/crawl4ai/pull/2327"><img src="assets/contributed-to/hall-crawl4ai.png" width="84" alt="Crawl4AI, merged" title="Crawl4AI" /></a>
  <a href="https://github.com/terrier-org/terrier-core/pull/271"><img src="assets/contributed-to/hall-terrier.png" width="84" alt="Terrier, merged" title="Terrier" /></a>
  <a href="https://github.com/apache/stormcrawler/pull/2244"><img src="assets/contributed-to/hall-stormcrawler.png" width="84" alt="StormCrawler, merged" title="Apache StormCrawler" /></a>
  <img src="assets/contributed-to/hall-empty.png" width="84" alt="" title="To unlock" />
  <img src="assets/contributed-to/hall-empty.png" width="84" alt="" title="To unlock" />
</p>

- [scrapy/scrapyd#579](https://github.com/scrapy/scrapyd/pull/579): docs for running scrapyd as a Linux service
- [unclecode/crawl4ai#2327](https://github.com/unclecode/crawl4ai/pull/2327): fix for proxy passwords with special characters
- [terrier-org/terrier-core#271](https://github.com/terrier-org/terrier-core/pull/271): restored the TREC indexing docs after the wiki went offline
- [apache/stormcrawler#2244](https://github.com/apache/stormcrawler/pull/2244): punycoded the host in politeness, partition and robots.txt keys

---

## Stack

**Daily drivers**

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

**When the project asks nicely**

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

**Currently fighting with**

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

<img src="https://flagcdn.com/w80/tn.png" width="22" align="top" alt="" /> Arabic &nbsp;·&nbsp; <img src="https://flagcdn.com/w80/fr.png" width="22" align="top" alt="" /> French &nbsp;·&nbsp; <img src="https://flagcdn.com/w80/gb.png" width="22" align="top" alt="" /> English

Computer engineering graduate from ISI, Université de Tunis El Manar. Survived it, mostly.
