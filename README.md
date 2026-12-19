# 30-day returns by diagnosis

Which group had the highest share of readmissions?

**Heart failure had a 22.54% readmission rate, 2.93 percentage points above the pooled rate of 19.61%.**

![30-day readmission rate by diagnosis](preview.svg)

[SQL query](analysis.sql) · [Results table](results.csv) · [Python pipeline](run.py)

## Run the analysis

Download and extract the repository, or clone it. Run the following commands in the project folder with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python run.py
```

Open [index.html](index.html) locally in a browser. The report works offline. Change the filter or metric to explore the results. Import [results.csv](results.csv) into a BI tool for further analysis.

## Method

Python loads the included input.csv snapshot into SQLite, executes [analysis.sql](analysis.sql) and checks the output before building the HTML report. See [run.py](run.py) for the validation rules.

The SQL uses a ratio of sums for the pooled rate. A simple mean would give each diagnosis equal weight despite different admission counts.

## Interpretation limits

The denominator is index admissions across three groups, not unique people. These unadjusted historical US Medicare rates cannot be used to rank hospitals or predict individual outcomes. Observation and ED-only percentages are published rounded figures.

## Data provenance

[BMJ • US Medicare, 2008–16](https://pmc.ncbi.nlm.nih.gov/articles/PMC7190056/) • Snapshot prepared December 19, 2026.

Portfolio project by Mohamed Timoney. Developed with AI assistance.
