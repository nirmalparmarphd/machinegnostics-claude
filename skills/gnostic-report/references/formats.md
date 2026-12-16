# Report formats

The report is written once, as one markdown source with the 13 sections in order, then converted. Choose the format with the user (see `quick-actions.md`).

## Word (.docx) and HTML

Convert the markdown with pandoc:

- Word: `pandoc report.md -o report.docx`
- HTML with the figures inside the file: `pandoc report.md --standalone --embed-resources -o report.html`
- PDF from the Word file, if the user asks for a PDF from it: `soffice --headless --convert-to pdf report.docx`

Figures are linked as PNG files in the same folder as `report.md`. Keep the disclaimer as the last section.

## Test result (version 0.1, sandbox)

Test source: a short report on the chapter 27 data, with one table, two figures and the scope section. Results:

- `report.docx` built with pandoc and rendered by LibreOffice to 3 pages, with the table and both figures present.
- `report.html` built with `--embed-resources`, 208 KB, with the figures inside the file.

Not yet tested: the full 13-section report, the Docs format (Claude's own document tool, the plugin default), and the layout of the HTML in a browser.

## Default

The default remains the Docs format. The Word and HTML conversions above are used when the user chooses them.
