# Enterprise Job Market Sentinel 🛰️

An automated data engineering pipeline designed to bypass dynamic client-side rendering walls, scrape multi-page technical job listings from premier corporate architectures (Amazon & Microsoft), and structure unstructured text into an analytical relational schema.

## 🛠️ Tech Stack & Tools
* **Language:** Python 3.12
* **Automation Engine:** Playwright (Headless Chromium Cluster orchestration)
* **Database Layer:** SQLite3 (Relational Storage Architecture)
* **Scheduling:** Windows Task Scheduler / Cron Daemons

## 🧬 Data Pipeline Architecture
1. **Extraction (E):** Spins up human-configured headless browser contexts to navigate dynamic JavaScript single-page applications (SPAs). Executes explicit UI waiting strategies and pagination clicks to sweep across multiple sequential page layers without triggering firewall thresholds.
2. **Transformation (T):** Extracts full-text job blocks, maps dynamic layouts into consistent programmatic schemas, handles latency shifts using structured exception blocks, and performs case-insensitive textual keyword frequency matching against core tooling frameworks.
3. **Loading (L):** Routes sanitized streams into a normalized SQLite relational layout comprising a core tracking indices master table (`corporate_jobs`) and a dependent relational tooling table (`market_skills`) utilizing an `INSERT OR IGNORE` transaction profile to track data over time without creating record duplicates.

## 📁 Repository Structure
```text
├── db_setup.py          # Relational SQLite database initialization matrix
├── main.py              # Operational core runtime & multi-page browser loop
├── requirements.txt     # Locked project dependencies (Playwright)
└── README.md            # Comprehensive project portfolio documentation
