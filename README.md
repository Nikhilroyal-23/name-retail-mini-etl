# Name Retail Mini ETL

A beginner-friendly Python ETL (Extract, Transform, Load) project.

## Project Setup

### 1. Create a Virtual Environment
```bash
python -m venv .venv
```

### 2. Activate the Virtual Environment

**On Windows:**
```bash
.venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## Running the Project

### Run the ETL Script
```bash
python -m src.etl
```

### Run Tests
```bash
pytest
```

## Project Structure

```
name-retail-mini-etl/
├── src/              # Source code
├── tests/            # Test files
├── data/
│   ├── raw/          # Raw input data
│   └── processed/    # Processed data
├── db/               # Database files
├── docs/             # Documentation
├── .gitignore        # Git ignore rules
└── requirements.txt  # Python dependencies
```

## Notes

- Data in `data/raw/` and `data/processed/` is excluded from git
- Database files in `db/` are excluded from git
- Remember to activate the virtual environment before working on the project 
