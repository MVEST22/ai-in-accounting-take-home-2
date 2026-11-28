# Monthly customer experience workflow

Start in this directory. Read AGENTS.md and both monthly skills. Use the original CSV record numbers printed by `python show.py monthly.csv` (the console preview is abbreviated; read full titles and bodies for classification). Keep one line in the reviewed labels file per retained record: the number followed by space-separated tags, or just the number for a review without a supported aspect. The report validates exact coverage. Theme letters and sentiment symbols are defined in report.py. Record new theme proposals and their approval status in a plain-text monthly note.

Run `python report.py YYYY-MM monthly.csv reviewed.labels monthly-note.txt report.html`. For a comparison, append the preceding calendar month's CSV path. The HTML includes the source title and body for each record. Keep generated reports and review evidence separate from the public repository pending author review.
