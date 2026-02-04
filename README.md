# DuckDB Python POC (Tool-driven)

This is a small, local **Python + DuckDB proof of concept** that demonstrates:
- DuckDB as an embedded analytical database
- Simple natural-language-like queries mapped to SQL
- A safe, read-only query execution loop

## Project Structure
```
duckdb_poc/
├── app.py              # CLI app (question → SQL → result)
├── seed_duckdb.py      # Creates & seeds the DuckDB database
├── requirements.txt    # Python dependencies
├── README.md
└── poc.duckdb          # Created after seeding
```

## Prerequisites
- Python 3.9+
- pip

## Setup
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Seed the Database
```bash
python seed_duckdb.py
```
You should see:
```
Seeded DuckDB at poc.duckdb | customers=4 | orders=8
```

## Run the App
```bash
python app.py
```

### Example Queries
- `total sales`
- `orders by status`
- `orders for aparna`
- `show orders`

## Why DuckDB?
- Zero infrastructure (embedded DB)
- Columnar, OLAP-friendly
- Excellent for local analytics, POCs, and agent-driven SQL tools

## Next Extensions
- Add schema introspection as a tool
- Plug in an LLM for SQL generation
- Add SQL validation / guardrails
- Expose as a FastAPI service

This POC is intentionally simple and designed to evolve into an agentic / tool-driven architecture.
