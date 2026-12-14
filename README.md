<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" alt="Aradhya Rahul Pandey — Machine Learning Engineer building autonomous, agentic and multimodal AI systems" width="100%"></picture>

<a href="#about"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pill-about-dark.svg"><img src="assets/pill-about-light.svg" alt="About"></picture></a> <a href="#experience"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pill-experience-dark.svg"><img src="assets/pill-experience-light.svg" alt="Experience"></picture></a> <a href="#projects"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pill-projects-dark.svg"><img src="assets/pill-projects-light.svg" alt="Projects"></picture></a> <a href="#skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pill-skills-dark.svg"><img src="assets/pill-skills-light.svg" alt="Skills"></picture></a>

</div>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%" aria-hidden="true"></picture></p>

## About

I'm a Computer Science & Engineering undergraduate at **SRM Institute of Science and Technology**, Chennai, specializing in Software Engineering. My work sits at the intersection of **large language models, agentic orchestration, and multimodal machine learning**, with a strong emphasis on shipping reliable, well-tested systems.

- **Currently:** ML Intern at the **Indian Institute of Science (IISc), Bengaluru**, building autonomous AI systems for scientific research
- **Focus areas:** LLMs, Retrieval-Augmented Generation, agentic workflows (LangGraph, MCP), multimodal ML
- **Growing into:** AI product management — understanding user problems, prioritizing what matters, and turning models into products people use
- **Certified:** AWS Machine Learning Engineer – Associate · AWS AI Practitioner
- **Education:** B.Tech, CSE (Software Engineering) · CGPA 8.5/10 · Expected May 2027

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg"><img src="assets/metrics-light.svg" alt="Selected results: 91% plate-recognition accuracy, 30% less manual QA effort, 2x faster study pipeline, 25–30 FPS real-time inference" width="100%"></picture>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%" aria-hidden="true"></picture></p>

## Experience

### Machine Learning Intern — Indian Institute of Science (IISc), Bengaluru
*Solid State & Structural Chemistry Unit · Jan 2026 – Jun 2026*

- Built **RoboChemist**, an AI-powered autonomous laboratory platform that automates the full experimentation lifecycle — from experimental design and execution to automated PDF reporting.
- Engineered a master AI orchestrator that accepts natural-language or GUI input to schedule trials, analyze sensor data, and automatically optimize reaction parameters.

### Software Engineering Intern — ARTPARK (AI & Robotics Technology Park), Bengaluru
*Jun 2025 – Jul 2025*

- Reduced manual QA effort by **30%** by building a GitHub Actions + SonarQube CI/CD pipeline with **85%** line coverage.
- Reduced regressions by **40%** through a suite of 50+ pytest tests.
- Deployed a real-time license plate recognition system (YOLOv8 + EasyOCR) achieving **91%** accuracy across 2,000+ test images.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%" aria-hidden="true"></picture></p>

## Projects

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/aura-dark.svg"><img src="assets/aura-light.svg" alt="AURA pipeline: PDF, chunker, local and cloud models in parallel, recombination, seven study artifacts" width="100%"></picture>

**AURA — AI-powered academic study assistant.** A hybrid local + cloud LLM pipeline that converts raw PDFs into seven structured study artifacts — summaries, MCQs, flashcards, flowcharts, and more — in under 15 seconds.

<details>
<summary><b>Engineering highlights</b> · Python · BART · FLAN-T5 · Hugging Face</summary>
<br>

- Fine-tuned `bart-large-cnn` and `flan-t5-base`, improving ROUGE-1/2/L by up to **15%** over baseline.
- Halved end-to-end latency (~90s → ~45s) by running GPU and cloud inference concurrently with a three-thread executor.
- Designed a custom chunking and beam-search recombination algorithm to overcome BART's 1,024-token context limit.

</details>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/echomind-dark.svg"><img src="assets/echomind-light.svg" alt="EchoMind architecture: text, face and audio models feed a weighted late-fusion layer served by FastAPI" width="100%"></picture>

**EchoMind — multimodal emotion intelligence.** A real-time emotion recognition system that fuses text, facial, and audio signals.

<details>
<summary><b>Engineering highlights</b> · Python · RoBERTa · FastAPI · Computer Vision · Audio ML</summary>
<br>

- Fine-tuned RoBERTa-base on GoEmotions (58K samples), achieving weighted F1 ≥ **0.65**; model published to the Hugging Face Hub.
- Increased webcam inference throughput from 5–12 FPS to **25–30 FPS** via a decoupled background inference thread.
- Built a weighted late-fusion layer across text, face, and audio with user-adjustable weights, served through FastAPI.

</details>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/engram-dark.svg"><img src="assets/engram-light.svg" alt="Engram architecture: text is extracted into entities and relations, resolved, conflict-checked and stored as a temporal knowledge graph; questions are answered by decay-weighted Dijkstra retrieval, ranking and LLM insight synthesis" width="100%"></picture>

**[Engram](https://github.com/aradhyap21/Engram) — AI memory engine.** Stores knowledge as a temporal knowledge graph whose edges fade along the Ebbinghaus forgetting curve. Instead of returning merely similar text like RAG, it retrieves *causally relevant* memories with Dijkstra and synthesizes new insights from non-obvious connections.

<details>
<summary><b>Engineering highlights</b> · Python · FastAPI · NVIDIA NIM · PostgreSQL · Knowledge graphs</summary>
<br>

- LLM-powered extraction (NVIDIA NIM) turns text, PDFs and Word documents into typed entities and relationships.
- Entity resolution combines embedding search with LLM scoring (`MERGE` / `CREATE_NEW` / `RELATED_SUBENTITY` / `NEEDS_REVIEW`), so no silent duplicates.
- Temporal conflict detection: exclusive facts such as `lives_in` invalidate older edges instead of overwriting them.
- Decay-aware retrieval runs multi-source Dijkstra over edges weighted by `R = e^(-t/S)`; frequently retrieved memories grow stronger, and newer facts and question-matching relations rank first.
- Includes a Recursive Language Model that answers over long context by letting the LLM write code and recurse on slices of the data.
- Supabase (PostgreSQL) storage with a SQLite fallback, a Cytoscape.js graph UI, and CI on Python 3.10, 3.12 and 3.13.

</details>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/asql-dark.svg"><img src="assets/asql-light.svg" alt="ASQL architecture: SQL files are parsed into ASTs, checked by six deterministic anti-pattern rules, flagged with severity and rewritten, cost-checked with SQLite EXPLAIN, and reported as terminal output, JSON and an HTML dashboard" width="100%"></picture>

**[ASQL](https://github.com/aradhyap21/ASQ-) — SQL anti-pattern detection engine.** Like ESLint for SQL: point it at a folder of queries and it deterministically flags anti-patterns with exact file and line numbers, explains why they hurt performance, and generates an executable rewrite for each one.

<details>
<summary><b>Engineering highlights</b> · Python · sqlglot · Static analysis · SQLite · Three.js</summary>
<br>

- Parses SQL into abstract syntax trees with `sqlglot` — grammar-level analysis instead of ML, so findings are deterministic with no hallucinations.
- Six anti-pattern rules (`SELECT *`, non-sargable predicates, cartesian joins, leading wildcards, unnecessary `IN` subqueries, `UNION` without `ALL`), each with a severity from `CRITICAL` to `LOW` and syntax-valid inline annotations.
- AST-based rewriter produces an alternative query for every rule; a SQLite `EXPLAIN QUERY PLAN` cost proxy separates full table scans from index use.
- Outputs a terminal summary, schema-validated `findings.json`, and an interactive HTML dashboard (Three.js, Chart.js) with filters and side-by-side original vs. rewritten code.
- 77 unit and integration tests at 89% engine coverage; stress-tested on 2,600+ benchmark files from Spider, BIRD, TPC-H and the Join Order Benchmark.

</details>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%" aria-hidden="true"></picture></p>

## Skills

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg"><img src="assets/skills-light.svg" alt="Skills — Languages: Python, C++, SQL; ML and AI: PyTorch, Hugging Face Transformers, LLM fine-tuning, RAG, LangGraph, MCP, OpenAI API; Vision and audio: YOLOv8, EasyOCR, multimodal fusion; Backend and data: FastAPI, Pandas, Streamlit; Cloud and DevOps: AWS SageMaker, AWS Bedrock, Docker, GitHub Actions, SonarQube, pytest" width="100%"></picture>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,cpp,pytorch,aws,docker,fastapi,githubactions&perline=7" alt="Python, C++, PyTorch, AWS, Docker, FastAPI, GitHub Actions"/>
</p>

### Certifications

| Certification | Issuer | Date |
| :-- | :-- | :-- |
| Machine Learning Engineer – Associate | Amazon Web Services | Apr 2026 |
| AI Practitioner | Amazon Web Services | Mar 2026 |

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%" aria-hidden="true"></picture></p>

## GitHub Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.vercel.app/graph?username=aradhyap21&bg_color=0E1116&color=A7ADB8&title_color=ECEEF1&line=9D8CFF&point=FF6A3D&area_color=9D8CFF&area=true&hide_border=true&custom_title=Contributions">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=aradhyap21&bg_color=FAF8F4&color=4F535A&title_color=14161A&line=5B47E0&point=E0441C&area_color=5B47E0&area=true&hide_border=true&custom_title=Contributions" alt="Contribution activity graph" width="100%">
</picture>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=aradhyap21&hide_border=true&background=0E1116&stroke=2A3342&ring=9D8CFF&fire=FF6A3D&currStreakNum=ECEEF1&sideNums=ECEEF1&currStreakLabel=FF6A3D&sideLabels=A7ADB8&dates=A7ADB8">
  <img src="https://streak-stats.demolab.com/?user=aradhyap21&hide_border=true&background=FAF8F4&stroke=D5CFC3&ring=5B47E0&fire=E0441C&currStreakNum=14161A&sideNums=14161A&currStreakLabel=E0441C&sideLabels=4F535A&dates=4F535A" alt="GitHub streak statistics">
</picture>
</p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%" aria-hidden="true"></picture></p>

<div align="center">

### Let's build something together

Open to collaboration on AI/ML research, agentic systems, production ML engineering, and AI product management.

<a href="https://www.linkedin.com/in/aradhya-rahul-pandey-788790301"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pill-linkedin-dark.svg"><img src="assets/pill-linkedin-light.svg" alt="LinkedIn"></picture></a> <a href="mailto:arp21092005@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pill-email-dark.svg"><img src="assets/pill-email-light.svg" alt="Email"></picture></a> <a href="https://github.com/aradhyap21"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pill-github-dark.svg"><img src="assets/pill-github-light.svg" alt="GitHub"></picture></a>

</div>
