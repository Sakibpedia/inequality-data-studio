# Inequality & Data Studio — detailed use cases

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com> — MIT License.

This guide assumes the standalone executable at `dist/inequality-data-studio.exe`, but every
command also works from an installed Python package by replacing the executable
with `inequality-data-studio`.

## 1. First run and capability discovery
```powershell
.\dist\inequality-data-studio.exe --version
.\dist\inequality-data-studio.exe list
.\dist\inequality-data-studio.exe explain gini_inequality
.\dist\inequality-data-studio.exe self-test
```
`self-test` runs every bundled engine against its own example and prints PASS or
FAIL per module. It is the fastest way to confirm an installation is healthy.

## 2. Analyse one dataset
```powershell
.\dist\inequality-data-studio.exe run gini_inequality examples/gini_inequality.json --json
```
The `--json` output contains `module`, `title`, `result` and `insight`. Save it
with `> result.json` for a reproducible audit trail.

## 3. Human-readable briefing
```powershell
.\dist\inequality-data-studio.exe run gini_inequality examples/gini_inequality.json
```
This prints the table of results followed by the plain-language `AI analyst`
interpretation, which can be pasted directly into a memo.

## 4. Publish an HTML report
```powershell
.\dist\inequality-data-studio.exe run gini_inequality examples/gini_inequality.json --report briefing.html
```
The report is a single self-contained HTML file with inline CSS, an SVG chart
of every numeric field, the result table and the insight. It opens in any browser.

## 5. Validate data before analysis
```powershell
.\dist\inequality-data-studio.exe validate gini_inequality my-data.json
```
Validation reports exactly which required keys are missing and exits 2, so bad
input is caught before a result is produced.

## 6. CSV input from a spreadsheet
```powershell
.\dist\inequality-data-studio.exe run gini_inequality export.csv --json
```
CSV columns are read as named lists of values. Export a tidy sheet with one
column per required key from the module's `explain` output.

## 7. Weekly batch reporting
Place files named `case.<module>.json` in a folder, then:
```powershell
.\dist\inequality-data-studio.exe batch reports\incoming --outdir reports\out
```
Every input produces a `<name>-result.json` and a `<name>-report.html`. Schedule
this with Windows Task Scheduler for unattended reporting.

## 8. Desktop GUI workflow
Double-click `dist/inequality-data-studio.exe`. Choose a module, load a JSON or CSV file with
**Load file**, press **Run analysis**, inspect the result, and press **Save HTML**
to export. **Run all** attempts every module on the same dataset and reports
which ones were compatible; **Batch folder** runs a directory; **Self-test**
diagnoses the installation.

## 9. Research cross-check
Run two or more modules on the same dataset, then compare their insights. The
deterministic engines share one input contract, so a conclusion that survives
several analytical lenses is more credible than one from a single statistic.

## 10. Teaching and audit
Open `src/inequality_data_studio/engines.py`, find the engine for a module, and change an input
value in an example. Rerun the command and compare the report. Every figure is
traceable to a short formula with no hidden state or network dependency.

## Module reference
- `gini_inequality`
- `poverty_profile`
- `hdi_calculator`
- `econ_data_cleaner`
- `src/inequality_data_studio/engines.py`
- `src/inequality_data_studio/analysis.py`
- `src/inequality_data_studio/cli.py`
- `src/inequality_data_studio/gui.py`
- `examples/*.json`
- `docs/hero.png`
- `dist/inequality-data-studio.exe`

## Troubleshooting
- `error: <module> requires ...` — add the missing keys shown by `explain`.
- `error: unknown module ...` — copy a name from `list`.
- `self-test` FAIL — reinstall or rebuild the executable; no data is altered by a self-test.
- GUI does not open — run `inequality-data-studio --version` in a terminal to confirm the binary starts.
