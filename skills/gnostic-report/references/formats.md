# Report formats

The report is written once, as one markdown source (`report.md`) with the 13 sections in order, then converted. Choose the format with the user (`report_format` in `status-and-decisions.md`). Word is the default.

## Conversion

- Word: `pandoc report.md -o report.docx`
- HTML with the figures inside the file: `pandoc report.md --standalone --embed-resources -o report.html`
- PDF: build the Word file, then `soffice --headless --convert-to pdf report.docx`

Figures are PNG files in the same folder as `report.md`, linked by relative path. Keep the disclaimer as the last section.

## When a tool is missing

- No pandoc: use the platform's own Word or PDF skill if it has one, from the same markdown. Otherwise ask the user before installing pandoc.
- No LibreOffice for the PDF: deliver the Word file and say why the PDF was not built.

Check the result opens and contains every table and figure before delivering it.
