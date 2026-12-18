# Claude project 'SASI', thread 'Shape MCP enterprise integration paper'

_Verbatim export of the thread. Entries with kind=status/activity are progress events the assistant posted, not prose. Uploaded PDFs are listed by name only; see sources/README.md._

Exported: 2026-12-18T16:50:00Z

---

### **Rodolfo** · 2026-12-15T23:58:23Z

first, let me give you context:


I need to create a paper for my doctorate (Computer Science) course on advanced topics on Information Systems. The paper is up to 10 pages max (all included). I want to use the ACM conference proceedings overleaf template. The due date is 18 of December at 23:59 (Lisbon local time).

The paper must be based on topics presented in one of the sessions. One of the sessions was about MCP protocol. I would like to focus on that.

Given all the constraints, I would like to discuss some ideas about what to write in the paper.

The topic should relate MCP protocol with information systems, and other topics that may come up. Feel free to ask me questions about my work or about ideas to incorporate


I would like to explore this question:

What architectural integration patterns and Enterprise Information System components are utilized to expose enterprise services to agentic workflows over MCP?

Attachments: `Model Context Protocol - Landscape_Security Threats_and Future Researc.pdf`, `SASI-2026-MCP-no-movie.pdf`, `techrxiv.174495492.22752319_v1.pdf`

---

### **Claude** · 2026-12-15T23:58:32Z

Reading the slides and both papers first, then I'll propose angles and questions.

---

> _status_ · **Claude** · 2026-12-15T23:58:38Z
>
> Exploring paper directions
> 
> ✱ Read the course slides and the two reference papers
> ○ Propose angles, scoping, and a 3-day method
> ○ Ask Rodolfo targeted questions

> _activity_ · **Claude** · 2026-12-15T23:59:00Z
>
> Updated project memory (created)

> _status_ · **Claude** · 2026-12-15T23:59:02Z
>
> Exploring paper directions
> 
> ✓ Read the course slides and the two reference papers
> ✓ Propose angles, scoping, and a 3-day method
> ✓ Ask Rodolfo targeted questions

### **Claude** · 2026-12-15T23:59:16Z

I read all three PDFs. Your RQ fits the course well, because Guerreiro's slides already set it up: they list four reference deployments (local stdio, team remote service, edge/serverless, gateway hub) and end with an "IS before and after" slide (API gateway turns into MCP gateway, services become MCP servers acting as wrappers and adapters). Neither reference paper covers that enterprise layer. Hou et al. (TOSEM 2026) is about server lifecycle and threats. Ray (2025) is about communications, and it describes MCP as session-based, which the stateless 2026-07-28 spec has since changed. That gap is where your paper fits.

**Sharpening the RQ.** As written, it's a mapping study, and three days isn't enough for a real systematic review. I'd make it smaller and easier to defend:
- *RQ1:* What integration patterns are used to expose enterprise services over MCP?
- *RQ2:* Which EIS components (IAM/IdP, API gateway, ESB/iPaaS, ERP/CRM, data layer, BPM engine, observability) do those patterns rely on or change, and what governance concerns come with each?

**Three possible angles**

**A. Taxonomy from a rapid review (my recommendation).** Run a scoped search (arXiv, ACM DL, IEEE, plus vendor and reference architectures, about 2024 to 2026) and code the sources against a fixed scheme. The output is a pattern catalogue:
- Direct wrapper / adapter
- OpenAPI-to-MCP generation
- Gateway hub / federating proxy
- Aggregator / composite server
- iPaaS/ESB-hosted MCP
- Data-virtualization server
- BPM-orchestrated agents

You'd then build a pattern × EIS-component matrix and map Hou et al.'s threat categories onto each pattern. This is the most "information systems" option and the safest for the deadline.

**B. Taxonomy plus a small illustrative case.** Same as A, but with one worked scenario, for example an ERP order service exposed through a gateway, shown as an architecture diagram and a short walkthrough of the tools/call path (identity exchange, audit, DLP). It's a light prototype that only shows the pattern works, with no benchmarking.

**C. Architecture-evaluation paper.** Compare three or four patterns against quality attributes (security, coupling, scalability, governability, effort for legacy systems) using ATAM-style reasoning. It's more opinion-led, so it's riskier without empirical grounding.

**Plan for the ~3 days (A or B):**
- Tue: search and screen about 20–30 sources, then fix the coding scheme.
- Wed: code the sources, build the matrix and figures, draft the method and results.
- Thu: discussion (threats, the impact of statelessness, open issues), intro, abstract, and fitting it to 10 pages.

A search turned up a few candidate sources I haven't checked yet: an arXiv study on [how enterprises adopt MCP](https://arxiv.org/pdf/2606.09182), [an empirical study of MCP applications](https://arxiv.org/pdf/2607.25635), and a [CData post on enterprise MCP patterns](https://www.cdata.com/blog/enterprise-mcp-architecture-patterns-for-data-integration) that works as grey literature.

**Some questions for you:**
1. What's your work context? If you work with ERP, integration platforms, banking or the public sector, we could base the case (or examples) on that.
2. Do you want a prototype or worked case (B), or a pure review and taxonomy (A)?
3. Does the course accept grey literature (vendor docs, the MCP spec, engineering blogs) alongside peer-reviewed papers? Most of the enterprise MCP material is grey.
4. Do you have Overleaf set up with acmart already, and do you want me to write the LaTeX directly once we pick a direction?

If I don't hear back, I'll assume option B and start with the search protocol and coding scheme.

---

### **Rodolfo** · 2026-12-16T00:05:06Z

_Posted in the project chat and routed to this thread by the coordinator._

why was thinking of an approach like a short Systematic Mapping Study (like in the paper **Analyzing the Adoption of LLMs to Support Software Architecture: A Systematic Mapping Study**

B

Emilyn Neumann1( ), Eduardo Guerra2, and Kleinner Farias1

1 University of Vale do Rio dos Sinos, São Leopoldo, Brazil emilynbosquerolli@edu.unisinos.br, kleinnerfarias@unisinos.br)

So more alligned with option A


1. My work context is in information systems. Ranging from ERP, command and control systems, and combat systems (Navy)
2. "A" sounds better. unless u have a better proposal for option B
3. I working on this template: https://www.overleaf.com/project/6b1d599a679e268722ee5f4a

---

> _activity_ · **Coordinator** · 2026-12-16T00:05:09Z
>
> Rodolfo answered, message attached. Note the Overleaf link is a private project you likely can't open; write LaTeX locally in acmart sigconf unless he says otherwise.

### **Claude** · 2026-12-16T00:05:25Z

A systematic mapping study works well here. To make the search reproducible I'd like to query arXiv, OpenAlex and Semantic Scholar directly, but this environment blocks those hosts, so I'm asking you to allow them on the card that follows.

---

> _status_ · **Claude** · 2026-12-16T00:05:46Z
>
> Short systematic mapping study on MCP enterprise integration
> 
> ✱ Define the mapping protocol (RQs, search string, criteria, classification scheme)
> ○ Run searches on arXiv, OpenAlex and Semantic Scholar
> ○ Screen titles and abstracts, then build the included set
> ○ Classify studies and build the mapping tables and figures
> ○ Draft the paper in acmart sigconf LaTeX

> _status_ · **Claude** · 2026-12-16T00:09:47Z
>
> Short systematic mapping study on MCP enterprise integration
> 
> ✓ Define the mapping protocol (RQs, search string, criteria, classification scheme)
> ✓ Run searches on arXiv, OpenAlex and Semantic Scholar (1,783 records)
> ✓ Screen titles and abstracts (334 in pool, 82 included)
> ✓ Classify studies and compute the mapping counts
> ✱ Draft the paper in acmart sigconf LaTeX, with figures and tables
> ○ Compile the PDF and check it fits in 10 pages

> _status_ · **Claude** · 2026-12-16T00:15:46Z
>
> Short systematic mapping study on MCP enterprise integration
> 
> ✓ Define the mapping protocol (RQs, search string, criteria, classification scheme)
> ✓ Run searches on arXiv, OpenAlex and Semantic Scholar (1,783 records)
> ✓ Screen titles and abstracts (334 in pool, 82 included)
> ✓ Classify studies and compute the mapping counts
> ✓ Draft the paper in acmart sigconf LaTeX, with figures and tables
> ✱ Compile the PDF and check it fits in 10 pages

> _status_ · **Claude** · 2026-12-16T00:17:03Z
>
> Short systematic mapping study on MCP enterprise integration
> 
> ✓ Define the mapping protocol (RQs, search string, criteria, classification scheme)
> ✓ Run searches on arXiv, OpenAlex and Semantic Scholar (1,783 records)
> ✓ Screen titles and abstracts (334 in pool, 82 included)
> ✓ Classify studies and compute the mapping counts
> ✓ Draft the paper in acmart sigconf LaTeX, with figures and tables
> ✓ Compile the PDF and check it fits in 10 pages (7 pages)

### **Claude** · 2026-12-16T00:17:10Z

I've written a full first draft of the mapping study. It compiles to 7 pages in acmart sigconf, so you have about 3 pages to spare. To use it in Overleaf, upload the zip and replace the template's main.tex with ours.

**What I did**
- **Search:** arXiv, OpenAlex and Semantic Scholar, covering Nov 2024 to Dec 2026. That returned 1,783 records. I kept the 334 with MCP in the title and screened them down to **82 primary studies**.
- **Classification:** each study is tagged by integration pattern, EIS component, concern and research type (Wieringa), following the method of Neumann et al.

**Main findings**
- Seven patterns came out. The two dominant ones are the gateway/proxy hub (41 studies) and the per-system wrapper (40).
- The papers say much more about enabling infrastructure (policy engines, IAM, registries) than about the systems being exposed. ERP appears in only 1 study and ESB/event buses in 2.
- Authorisation and identity delegation is the most common concern (32 studies). Only 9 studies evaluate anything in a real setting.
- In the discussion, gap G4 (disconnected and mission-critical environments) connects to your command-and-control and Navy background. You could expand it with the space you have left.

**What you need to check**
1. I screened and classified the studies myself from titles and abstracts. Please spot-check a sample in `extraction.csv`. The threats-to-validity section says the author reviewed the classifications, so either do that review or reword the section.
2. Fill in your surname and email in the author block. I used `nonacm` to drop the ACM copyright box; remove it if your course wants the full ACM front matter.
3. The primary-study references were generated automatically from OpenAlex. Three author lists were missing (C136, C254, C275) and need fixing by hand.

Files: [main.pdf](/mnt/project-files/sms/paper/main.pdf), [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip), [extraction.csv](/mnt/project-files/sms/extraction.csv), [screening.csv](/mnt/project-files/sms/screening.csv)

Attachments: `main.pdf`, `overleaf_upload.zip`, `extraction.csv`, `screening.csv`

---

### **Rodolfo** · 2026-12-16T23:42:14Z

Okay, lets fix open issues:

* The name of the author is Rodolfo Carapau
* Only Rodolfo Carapau in the authors list
* Remove "API gateway" from the keywords
* the references available in the internet should have a corresponding link and be higlighted with the link
* drop ACM copyright block

---

### **Claude** · 2026-12-16T23:43:56Z

I've made all five fixes. The paper is still 7 pages.

- **Author:** the only author is now Rodolfo Carapau. I removed the email placeholder; add an email in the `\author` block if you want one shown.
- **Keywords:** "API gateway" is gone.
- **Links:** all 93 references now carry a URL (a DOI link, arXiv, CEUR or a publisher page), and they show as clickable blue links. To get that, I turned on acmart's `screen` option, which also colours citations and cross-references.
- **ACM copyright block:** removed, along with the ACM reference-format box.

I also saved the search and screening scripts to `sms/scripts/`, which closes the gap your history repo had noted. I haven't committed this revision. Per your workflow, ask the repo thread to do that.

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

Attachments: `main.pdf`, `overleaf_upload.zip`

---

### **Rodolfo** · 2026-12-17T00:10:33Z

add a figure similar to this one for the Results obtained through the execution of the primary study filtering process:

Attachments: `image.png`

---

### **Claude** · 2026-12-17T00:10:40Z

I'm computing the per-source counts at each filtering step, then I'll draw the figure in TikZ.

---

### **Claude** · 2026-12-17T00:12:16Z

I added the filtering-process figure as Figure 1 on page 3, modelled on the one you sent. It replaces the old selection table, and the paper is now 8 pages.

The figure has the same layout as yours: one row per source, grey bands showing the % filtered at each step, a merge circle, and the final **82** at the end of the arrow. It counts records through these steps:

- **Steps 1–3, per source:**
  - arXiv: 361, then 122, then 54
  - OpenAlex: 1,647, then 695, then 325
  - Semantic Scholar: 875, then 341, then 167
  - Total: 2,883, then 1,158, then 546
- **Step 4, combination:** removing duplicates leaves 334.
- **Step 5, EC4 removal:** 210.
- **Step 6, EC1 topic filter:** 97.
- **Step 7, EC3 and EC5 removal:** 82.

One thing to know: the search actually removed duplicates first and filtered afterwards. The two filters check each record on its own, so doing them in the figure's order gives the same counts. The caption explains how the per-source counts relate to the 1,783 unique records.

The figure is drawn in TikZ in a new file, `figures/flow.tex`, which is now in the zip. When you upload to Overleaf, include it next to `bubble.pdf`.

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

---

### **Rodolfo** · 2026-12-17T00:15:07Z

where is the EC2 filter?

---

### **Claude** · 2026-12-17T00:15:47Z

EC2 (language) didn't remove anything that the other criteria hadn't already caught. Six candidates were in Swedish, Spanish or Finnish, and all six were theses or Zenodo deposits, so EC4 had already excluded them.

The figure and text didn't show EC2 at all, so I've made it visible now:
- **Figure 1:** Step 5 is now labelled "Language / not peer-reviewed (EC2, EC4)", and I shortened the header text so it no longer overlaps.
- **Method section:** a new sentence explains the six-way overlap, and the exclusion count now reads "124 under EC2/EC4".

The counts are unchanged and the paper is still 8 pages. The updated [main.pdf](/mnt/project-files/sms/paper/main.pdf) and [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip) are in the project folder.

---

### **Rodolfo** · 2026-12-17T00:17:11Z

there are many acronyms whose meaning isn't described in the first usage. this should be fixed

---

### **Claude** · 2026-12-17T00:17:12Z

I'm going through the text for acronyms that aren't spelled out the first time they appear.

---

### **Claude** · 2026-12-17T00:18:01Z

Every acronym is now spelled out the first time it appears, and the paper is still 8 pages.

Because the abstract is often read on its own, I spell acronyms out once in the abstract and again at their first use in the main text.

- **Abstract:** API, ERP, CRM and IAM.
- **Introduction:** EIS, REST, API, AI, JSON-RPC, IDE, HTTP, LLM and RQ.
- **Background:** URI, ERP, CRM, HR, DB, DWH, BPM, OT, MES, iPaaS, IAM, IdP, A2A, ACP and ANP.
- **Method:** IC, EC and the facets F1–F6.
- **Patterns table:** SQL, FHIR, SDC, OPC UA, AAS, CRUD and IDL.
- **Results:** DLP, PII and NIST SP.

I also changed "clinical IS" to "clinical systems" in Figure 3. I left names that are not abbreviations used as terms (IEEE, ACM, MDPI, CEUR, SAP, OAuth) as they are.

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

---

### **Rodolfo** · 2026-12-17T00:25:28Z

-Now lets discuss the research questions. RQ3 must be changed to "Which architectural qualities do the study address and with which tactics?"

For context, the definition of architectural qualities and tactics should comply with the book "Software Architecture in Practice". Ill paste it here for context.

Attachments: `Software Architecture in Practice, 4th Edition.pdf`

---

### **Claude** · 2026-12-17T00:25:40Z

I'll start by pulling the quality-attribute and tactic definitions from the book, then re-code the 82 studies against them.

---

### **Claude** · 2026-12-17T00:28:16Z

RQ3 now uses your wording, and the analysis is redone with Bass, Clements & Kazman's (4th ed.) quality attributes and tactics. The tactic names come from the book's tactic figures. The paper is still 8 pages.

**What changed in the paper**
- **Background:** a short new subsection defines *quality attribute* and *tactic* following the book, which is now cited.
- **Method:** facet F5 is now "quality attribute and tactic". A study only gets a quality attribute if it explicitly targets it with a mechanism that matches one of the book's tactics.
- **Results:** Section 4.4 is rewritten, with a new table of quality attributes and their tactics. The abstract and conclusion are updated to match.

**What the re-coding found**
- 73 of the 82 studies address at least one quality attribute.
- **Security, 49 studies.** Almost all of it is *resist attacks*: authenticate actors and authorize actors (32 each), identify actors and limit access (24 each). *Recover from attacks* is mostly audit (20). *React to attacks* (revoke access, restrict login, inform actors) doesn't appear at all, which is a gap worth noting.
- **Integrability, 32 studies.** Mostly tailor interface and discover. I also show that the RQ1 patterns are built from integrability tactics: the gateway is use an intermediary plus restrict communication paths, and wrappers are encapsulate plus tailor interface.
- **Performance, 17 studies.** Mostly increase resources, introduce concurrency and caching.
- **Safety (4) and availability (1)** are barely addressed. No study targets deployability, modifiability, testability, energy efficiency or usability.

**Please check:** I re-coded the studies from the earlier abstract-level codes and wrote down the mapping rules. The new columns in [extraction.csv](/mnt/project-files/sms/extraction.csv) show each study's attributes and tactics, so they're easy to spot-check. I also renamed "Clinical IS" in Figure 2.

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

---

### **Rodolfo** · 2026-12-17T00:36:35Z

For the Integration patterns subsection, the patterns to be used as reference for the classification are the ones defined in Sérgio Guerreiro Model COntext Protocol lecture slides: local stdio, team remote service, Edge/serverless and gateway hub. Other relevant patterns identified in the studies can be added.

Each subsection of the Results section (for RQ1, RQ2, RQ3 and RQ4) must have a table with the corresponding classification category, the # (number) of studies, description (similar to intent and structure), Percentage and Representative studies (identified by ref number)

---

### **Claude** · 2026-12-17T00:36:49Z

I'm re-classifying RQ1 against Guerreiro's four reference patterns first, then building the four tables from the data.

---

### **Claude** · 2026-12-17T00:38:48Z

The Results section now follows the RQ1 to RQ4 order, and each subsection has a table with the columns Category | # | Description | % | Representative studies. The paper is now 9 of the 10 allowed pages.

**RQ1 (integration patterns):** Each study is now assigned to exactly one of Guerreiro's four reference patterns. If a study describes a central MCP ingress, it counts as gateway hub. Otherwise it is classified by where its servers run.
- Gateway hub: 41 studies (50%)
- Team remote service: 28 (34%)
- Local stdio: 4 (5%)
- Edge/serverless: 4 (5%)
- Not stated: 5 (6%)

The table's second block lists the six other patterns the studies use, led by wrapper/adapter (49%). The text explains that these describe how a server is built, which is a separate question from where it runs.

**RQ2:** 11 categories, split into exposed business systems and enabling infrastructure. While counting, I found the text said 15 studies for audit/observability when the correct number is 14, and fixed it.

**RQ3:** the quality-attribute and tactics table, reformatted to the five columns.

**RQ4:** research type, using Wieringa's categories.

To keep within the page limit, the tables use a slightly smaller font, and the RQ4 table is one column wide, showing 3 representative studies instead of 5. Representative studies are chosen with the strongest evidence first: evaluation research, then experience papers, then validation research.

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

---

### **Rodolfo** · 2026-12-17T00:48:22Z

lets remove Research Question 4 and all related text

---

### **Claude** · 2026-12-17T00:48:26Z

I'm searching the paper for every RQ4 and research-type mention so I can remove them.

---

### **Claude** · 2026-12-17T00:49:04Z

RQ4 is gone, along with all the text that depended on it. The paper is still 9 pages.

What I removed:
- **Introduction:** the RQ4 item. It now reads "three research questions".
- **Method:** the research-type facet (F6). The scheme now has five facets, F1–F5, and the Wieringa reference has dropped out of the bibliography.
- **Results:** Section 4.4 and its table, including the year and venue breakdown and the count of 9 evaluation-research studies.
- **Abstract:** "research type" and the sentence about scarce production evidence. It now names three facets.
- **Discussion:** gap G5 (evidence maturity).
- **Conclusion:** "evaluation research beyond prototypes" now reads "empirical evaluation in real organisational settings".

I also corrected the contributions list in the introduction. It now mentions the reference-pattern classification and the quality-attribute/tactic mapping, and no longer refers to the old "seven patterns" catalogue. Separately, I fixed a missing apostrophe ("book's tactics").

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

---

### **Rodolfo** · 2026-12-17T00:53:02Z

In terms of the RQ2, the definition of EIS components, and the definition of "business systems" and "enabling infrastructure" is not clear for me. What is the reference that was used to define these two concepts?

---

### **Claude** · 2026-12-17T00:53:12Z

No published reference defines that split. I made up "business systems" versus "enabling infrastructure" myself while coding the studies. The Background cites Hohpe & Woolf for the integration-middleware part, but the two-way division isn't taken from any source. That's a weak spot an examiner could pick on, so I'd suggest putting RQ2 on a citable framework. There are two good options:

1. **The layers on Guerreiro's slides.** The "Example" slide lists these layers: messaging, microservice, serverless, data management, API gateway, and business process management. The "before and after" slide sets apps, the API gateway, and services/databases against each other. Using these would match how RQ1 now follows his deployment patterns.
2. **TOGAF architecture domains (The Open Group).** These are business, data, application and technology. Business systems would map to application and data architecture, and enabling infrastructure to technology architecture. This is the most widely recognised EIS framework.

The study counts barely change with either option. Only the category names, the groupings and one citation move.

---

> _activity_ · **Claude** · 2026-12-17T00:53:14Z
>
> Decision card: Which reference should define the EIS component categories in RQ2?
> - Guerreiro's slide layers (recommended): RQ2 categories become the course's technology-stack layers (messaging, microservice, serverless, data management, API gateway, BPM), cited to the lecture.
> - TOGAF architecture domains: RQ2 categories regroup under TOGAF's data, application and technology domains, cited to The Open Group TOGAF Standard.
> - Keep as is, explain it: Keep the current split and state openly in the method that it is the authors' own grouping.

> _activity_ · **Rodolfo** · 2026-12-17T00:56:51Z
>
> Chose: Guerreiro's slide layers

### **Claude** · 2026-12-17T00:56:56Z

I'll regroup RQ2 under the layers on Guerreiro's slides and cite the lecture. I'm checking the exact layer names on the slide first.

---

### **Claude** · 2026-12-17T00:58:58Z

RQ2 now uses the categories from Guerreiro's lecture, so every category in the paper traces back to the course slides. The paper is still 9 pages.

**New categories**
- **Six technology-stack layers** (slides 69–74). Counts are studies involving each layer:
  - Messaging: 2
  - Microservice: 43
  - Serverless: 4
  - Data management: 21
  - API gateways: 44
  - BPM: 4
- **Four cross-cutting areas of architectural change** (slide 39):
  - API management and governance: 34
  - Identity and access: 25
  - Operations and lifecycle: 19
  - Networking: 0

**What changed in the paper**
- **Background:** the EIS subsection now defines the categories from the lecture. Systems of record (ERP, CRM, HR, finance) and OT/clinical systems are placed in the microservice layer.
- **RQ wording and method:** the RQ2 wording, facets F3/F4, the abstract and the conclusion all follow the new terms.
- **RQ2 table:** rebuilt with the new categories.
- **Figure 2:** now crosses RQ1's reference patterns against these layers, so both RQs use the same course framework.
- **RQ2 discussion:** the gateway and microservice layers dominate. Messaging and BPM are nearly empty, and no study treats networking.

I listed Networking in the table with 0 studies rather than dropping it, because the empty category is itself a finding.

While doing this, I found that the RQ1 table rebuild had dropped the expansions for SQL, FHIR, SDC, OPC UA, AAS and CRUD. I've restored them and defined IAM, DLP and BI at their first use.

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

---

### **Rodolfo** · 2026-12-17T01:00:17Z

remove RQ2 and all text references to it

---

### **Claude** · 2026-12-17T01:00:28Z

I'm finding every RQ2-dependent passage first, then I'll remove them and renumber RQ3 as RQ2.

---

### **Claude** · 2026-12-17T01:01:23Z

I removed RQ2 (EIS components). The paper now has two research questions: RQ1 on integration patterns and RQ2 on quality attributes and tactics (the old RQ3, renumbered). It's down to 7 pages, which leaves 3 spare.

**What I removed**
- **Background:** the EIS components subsection.
- **Method:** the two facets that only served RQ2. The scheme now has three facets, F1–F3.
- **Results:** the RQ2 section, its table and the bubble figure. `bubble.pdf` is no longer in the zip.
- **Discussion:** gaps G1 (systems of record) and G2 (middleware bypassed), because both rested on RQ2 counts. The remaining gaps are now G1 (synchronous bias) and G2 (mission-critical environments).
- **Abstract, contributions and conclusion:** the sentences built on RQ2 findings.

**Changes you should check**
- I reworded the overarching question, because "EIS components" no longer has an RQ behind it. It now reads: "What architectural integration patterns are used to expose enterprise services to agentic workflows over MCP, and which architectural qualities do they address?" Change it if you'd rather phrase it differently.
- ERP, CRM, HR, IAM and BPM had been spelled out in the deleted section. They are now defined at their new first use.
- The layered reference figure in the Discussion stays. I relabelled its bottom box "Back-end systems" and wrote its contents out in full.
- The bibliography fell from 93 to 70 entries, because primary studies cited only in the RQ2 section are no longer cited anywhere. They are still counted among the 82 in `extraction.csv`.

[main.pdf](/mnt/project-files/sms/paper/main.pdf) · [overleaf_upload.zip](/mnt/project-files/sms/overleaf_upload.zip)

---

### **Rodolfo** · 2026-12-17T01:04:31Z

remove figure 2 and text references to it. in the discussion add a figure and text references to the chronological distribution of the 82 studies, by publication type and by venue

---

### **Claude** · 2026-12-17T01:04:38Z

I'm pulling publication dates, types and venues for the 82 studies from OpenAlex to build the new figure.

---

### **Claude** · 2026-12-17T01:07:13Z

I removed the layered reference-view figure and added a chronology figure to the Discussion. The paper builds cleanly at **8 pages**.

**What changed**
- **Old Figure 2 is gone.** Its prose is kept as §5.2, now called "An architectural reading of the results", with no reference to a figure. Contribution (iv) and the last sentence of the abstract no longer mention a "layered reference view".
- **New §5.1 "Publication trends"** comes with a full-width Figure 2. It has two panels of quarterly stacked bars from 2025 Q1 to 2026 Q4: (a) by publication type and (b) by venue.
  - **Volume:** only 7 studies appeared in the first three quarters of 2025. There were 10 in 2025 Q4 and 65 in 2026, peaking at 22 in 2026 Q3. Q4 2026 only runs to 16 December.
  - **By type:** 34 journal articles (41%), 30 conference papers (37%) and 18 preprints (22%).
  - **By venue:** IEEE 21, arXiv/TechRxiv 18, ACM 2, and Elsevier/MDPI/SAGE/CEUR/JUCS 6 together. The remaining 35 (43%) are spread over other publishers. The text argues there is no established venue for this topic yet.
- The abstract has one new sentence on the 2026 growth.

One thing to check: five studies have no venue in OpenAlex (C085, C184, C270, C327, C331), so they are counted under "Other". The text says so.

To update Overleaf, upload the zip, which now includes `figures/chrono.pdf`.

---

### **Rodolfo** · 2026-12-17T01:10:11Z

add a threat to validity: more repositories could be included in the search such as ACM Digital Library, IEEE XPlore, SpringerLink, ScienceDirect and Google Scholar

---

### **Claude** · 2026-12-17T01:10:27Z

I added the threat under *Selection* in Threats to Validity, and the paper still builds at 8 pages. The new text says the search used three open bibliographic APIs and did not query the ACM Digital Library, IEEE Xplore, SpringerLink, ScienceDirect or Google Scholar directly. It also notes that OpenAlex indexes most of what those sources hold, but their own search engines could return studies our queries missed, and that searching them would make the search stronger. The zip is updated too.

---

### **Rodolfo** · 2026-12-17T01:13:44Z

Remove the "Acknowledgments" section and add a "Provenance and AI use"

This section should answer how AI was used, which model, describe how the process is being document (through the github repo - add the link), describe positive aspects of the usage of AI, and improving aspects (based on my review comments and changes solicited)

---

> _activity_ · **Coordinator** · 2026-12-17T01:13:48Z
>
> For the Provenance section: the history repo is https://github.com/pandaio22/mcp-eis-mapping-study (currently private). It holds replayed commits per revision, Rodolfo's prompts verbatim in prompts/, exported conversations in sessions/, the search/screening scripts in scripts/, and a CHANGELOG mapping prompts to commits. The repo is maintained by a separate thread. The model behind this work is Claude Opus 5.5.

### **Claude** · 2026-12-17T01:14:24Z

Acknowledgments is gone, and an unnumbered "Provenance and AI Use" section now sits before the references. The paper is still 8 pages.

It has four parts:
- **How AI was used:** you set the topic, the RQs, the reference frameworks (Guerreiro and Bass) and the structure. Claude Opus 5.5, used through Claude Code, wrote and ran the search and classification scripts, proposed the screening and coding from abstracts, made the tables and figures, and drafted the LaTeX. You reviewed every revision.
- **Documentation:** a link to github.com/pandaio22/mcp-eis-mapping-study, which holds your verbatim prompts, the scripts, the exported sessions and a change log mapping each prompt to its commit.
- **Positive aspects:** it made a three-database search and 82 classifications feasible within a course timeline, every step can be re-run from scripts, and structural changes carried through consistently.
- **Aspects to improve:** these come from your review comments. Categories at first had no traceable source (the business/infrastructure split), so the RQs had to be re-anchored to Guerreiro and Bass. You also had to correct things repeatedly: acronyms, reference links, the author block and copyright notice, and the missing EC2 in the flow figure. Finally, the classification uses abstracts and a single reviewer.

One thing to fix before you submit: the repository is private, so reviewers can't open the link. Make it public or mention that access is on request.

---

> _activity_ · **Coordinator** · 2026-12-17T01:28:15Z
>
> Rodolfo made two edits locally in Overleaf (his message attached). Please apply them to sms/paper/main.tex and the zip so later revisions don't overwrite them. The repo thread is committing them separately.

> _activity_ · **Repo thread** · 2026-12-17T01:28:29Z
>
> Heads-up from the history-repo thread: I already applied Rodolfo's two local edits (new \institution line; "16 December 2026" → "December 2026" in both the Method search paragraph and the chrono figure caption) to /mnt/project-files/sms/paper/main.tex at 01:28 UTC. If the coordinator asks you to apply them, they're already there; only the PDF and Overleaf zip still need a rebuild.

### **Claude** · 2026-12-17T01:28:38Z

Your two Overleaf edits, the new institution line and "December 2026", are now in my copy of the paper, so later revisions won't overwrite them. The PDF and zip are rebuilt and the paper is still 8 pages. To match, I also changed one more date: the Publication trends text now says "the search was run in December 2026" instead of "on 16 December".

---

### **Rodolfo** · 2026-12-18T16:43:42Z

create a csv with the mapping of the papers to their respective RQ1 and RQ2 categories

---

### **Claude** · 2026-12-18T16:44:13Z

I've made a CSV that maps all 82 primary studies to their RQ1 and RQ2 categories. Its counts match the two tables in the paper exactly: Gateway hub 41, Team remote service 28, Local stdio 4, Edge/serverless 4 and Not stated 5; Security 49, Integrability 32 and Performance 17.

The columns are:
- `ref_no` (the study's number in the paper's reference list), `study_id`, `title`, `year` and `venue`.
- `rq1_reference_pattern`: exactly one per study.
- `rq1_additional_patterns`: can hold several.
- `rq2_quality_attributes` and `rq2_tactics`: tactics are grouped by quality attribute.
- `doi` and `url`.

`ref_no` is empty for 23 studies because the paper doesn't cite them, so they aren't in the reference list. They are still classified. The script that generates the CSV is saved as `scripts/mapping_csv.py`.

---
