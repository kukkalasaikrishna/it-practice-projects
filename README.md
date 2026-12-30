# IT Practice Projects

Small, working learning exercises in Python, SQL and Java. They run locally with standard tools; no API keys, paid services or real student data are required.

| Project | Tools | What it demonstrates |
| --- | --- | --- |
| [Expense Tracker](expense-tracker/) | Python, SQLite | Command-line arguments, exact currency calculations, SQL inserts and grouped reports |
| [Grade Report](grade-report/) | Java | Arrays, loops, input validation, averages and simple grading logic |
| [Contract Lab](api-contract-lab/index.html) | HTML, CSS, JavaScript | JSON parsing, recursive contracts, type/field validation, 24 automated tests |

## Try the projects

### Expense Tracker (Python 3.10+)

```sh
cd expense-tracker
python tracker.py add Books 120.50 --date 2026-01-01
python tracker.py add Travel 30 --date 2026-01-02
python tracker.py list
python tracker.py summary
python -m unittest -v
```

The example total is INR 150.50 on a fresh database. The local database is ignored by Git.

### Grade Report (Java 17+)

```sh
cd grade-report
java GradeReport.java 80 70 90
java GradeReport.java --self-test
```

The example average is 80.00%, grade B. The grading thresholds are illustrative, not an official university policy.

### Contract Lab (browser)

Open `api-contract-lab/index.html` locally in your browser. Try **Load failing example**, then **Run self-tests**. The tool handles sample JSON entirely in the browser, limits input and returns path-level issues. It is a learning-focused subset of JSON Schema, not a network/API client. No external requests, dependencies, API keys or personal records.

## About

These are AI-assisted starter exercises made for learning and further experimentation. Review the code, run the tests, and try extending each project. No real financial or academic records are included.
