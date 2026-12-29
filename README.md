# ai-agent-journey

My Python learning journey — weekly scripts building toward AI agent engineering.

## Project 0 — Data Cleanup CLI + LLM Caller

`project0.py` takes a messy expenses CSV, cleans it, stores it in SQLite,
summarises spending by category with SQL, asks Google Gemini for a 5-line
plain-English summary, and saves JSON and Markdown reports.

### Input format

A CSV file with the header: name,amount,date,category
Dates may be in mixed formats, text columns may have stray spaces, and
duplicate rows are allowed — the program cleans all three.

### Setup

1. Python with pandas and requests installed
   (in this project's venv: `pip install pandas requests`)
2. A free Gemini API key from Google AI Studio, stored as an
   environment variable — never in code:
   `setx GEMINI_API_KEY "your-key"`
   Then open a new Command Prompt so the variable takes effect.

### Run

`py project0.py`

To use a different CSV, edit `input_file` at the top of the script.

### Outputs

- `project0.db` — SQLite database holding the cleaned expenses table
- `report.json` — totals by category plus the LLM summary
- `report.md` — the same report in readable form

### Errors

A missing or unreadable input file prints one clear error line and
stops — no traceback.