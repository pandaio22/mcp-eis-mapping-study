# Claude project 'SASI', project chat (coordinator)

_Verbatim export of the top-level project chat. The coordinator routes work to threads; the paper itself was written in the paper thread (see 2026-12-15_paper-thread.json)._

Exported: 2026-12-16T23:40:00Z

---

> _onboarding_ · **Coordinator** · 2026-12-15T23:55:36Z
>
> Hi Rodolfo, welcome to your new project. I coordinate your work. Ask me a question or hand me a task, like researching a topic, drafting a doc, analyzing data, or fixing a bug, and I’ll either answer directly or start threads to work on it in parallel.
> 
> Threads run on their own, and you can track them in Overview. I’ll post updates when something finishes or needs you.
> 
> You can also tell me how you’d like to work together. Change my instructions, connect your tools and files, set up scheduled updates, or ask for something else entirely.

### **Rodolfo** · 2026-12-15T23:58:23Z

_Became the root of the paper thread; full text in 2026-12-15_paper-thread.json and prompts/001._

(see prompts/001-initial-brief.md)

---

### **Coordinator** · 2026-12-15T23:58:32Z

I'll read your three PDFs and come back with paper angles, a sharpened research question, and a few questions for you.

---

### **Coordinator** · 2026-12-15T23:59:22Z

I read your three PDFs. Your question fills a real gap: neither reference paper covers how enterprise systems are exposed over MCP, and the course slides already point there with the gateway hub and the before-and-after IS view.

I'd split it into two questions. RQ1 asks which integration patterns are used to expose enterprise services over MCP. RQ2 asks which enterprise components each pattern relies on or changes (identity, API gateway, ESB/iPaaS, ERP/CRM, data layer, BPM), and what governance concerns each one brings.

There are three ways to write it:
- **A. A rapid review and taxonomy.** You build a pattern catalogue and a matrix of patterns against those components, then map known MCP threats onto each pattern. This is the safest choice for the deadline.
- **B. A plus one worked case.** For example, an ERP order service exposed through an MCP gateway, shown with a diagram and a walkthrough of the call path. This is my recommendation.
- **C. A comparison of patterns against quality attributes.** It rests mostly on argument, so it's riskier without data behind it.

A few questions:
1. What's your work context (ERP, integration platforms, banking, public sector)? I can base the case on it.
2. Do you want A or B?
3. Does the course accept grey literature, like vendor docs, the MCP spec and engineering blogs? Most enterprise MCP material is grey.
4. Should I write the LaTeX directly in the ACM template?

If I don't hear from you, I'll go with B and start on the search plan.

---

### **Rodolfo** · 2026-12-16T00:05:06Z

(see prompts/002-choose-mapping-study.md)

---

### **Coordinator** · 2026-12-16T00:05:12Z

A short systematic mapping study fits well, and I'll set it up with the same structure as the Neumann et al. paper. Your ERP and Navy command-and-control background can serve as a running example, so the paper keeps a light case without adding a prototype. I can't open your Overleaf project, so I'll write the LaTeX in the ACM template for you to paste in.

---

### **Coordinator** · 2026-12-16T00:05:30Z

To run a reproducible literature search, I need access to arXiv, OpenAlex and Semantic Scholar, and this environment blocks them by default. There's a permission prompt in the paper thread asking to add those sites to the cloud environment, and it needs your Allow or Deny. If you deny it, I'll search through the web tools instead, and the search won't be as easy to reproduce.

---

### **Coordinator** · 2026-12-16T00:17:18Z

The first draft of the mapping study is done and runs to 7 of your 10 pages. The search kept 82 primary studies. The gateway hub and the per-system wrapper are the dominant patterns. ERP and ESB barely come up, and only 9 studies evaluate anything in a real setting. One gap the draft names, disconnected and mission-critical environments, connects to your Navy work, and you could use the spare pages to expand it.

Before you submit, there are three things to do:
- **Check the classifications.** I tagged every study from its title and abstract. Spot-check a sample in the extraction sheet, because the threats-to-validity section says you reviewed them.
- **Fill in the author block.** Add your surname and email.
- **Fix three references.** Their author lists are missing (C136, C254, C275).

To use it in Overleaf, upload the zip and replace the template's main.tex with the one inside.

Attachments: `main.pdf`, `overleaf_upload.zip`, `extraction.csv`

---

### **Rodolfo** · 2026-12-16T23:30:59Z

(see prompts/003-create-history-repo.md)

---

### **Coordinator** · 2026-12-16T23:31:09Z

I'll leave the paper thread as is and set up a GitHub repo that records the files, commits, and your prompts and conversations.

---
