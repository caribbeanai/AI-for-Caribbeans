# How to cite and verify this book

By [Adrian Dunkley](https://adriandunkley.net/) · [Contents](README.md)

For a lesson, cite **Adrian Dunkley**, the lesson title, the book title, the repository and the revision you used. On GitHub, open the file and press **Y** for a [link to that revision](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files). The [citation file](CITATION.cff) supplies the author and title.

**Source** · [caribbeanai/AI-for-Caribbeans](https://github.com/caribbeanai/AI-for-Caribbeans)

Keep the author and source line with a diagram or worksheet. Identify your changes and retain the credits for studies, datasets, contributors and third-party materials. The source’s own terms still apply. This note adds no licence restrictions. The author credit covers the book and its teaching material. It does not transfer authorship of the research it cites.

## Check a downloaded copy

Run `python3 verify_book.py` from the project folder using Python 3.10 or later. It checks the listed files against [the edition record](BOOK-FILES.json). A changed or missing file will appear by name. If your editor converts line endings, use an unmodified ZIP of the same revision to check the result.

The record lists each path in this edition with the book author, a source revision or a checksum, and the original path where applicable. It preserves existing packages and data formats that cannot take an extra credit line. The record excludes itself. A checksum identifies a change. Anyone able to replace both the file and the record could update both, so compare with a trusted GitHub revision when provenance matters.

## Reader and contributor notes

Start with the [worked course](field-course/README.md). Keep the exercises on paper if you prefer. The book examples are practice material. References identify the sources of factual claims and the limits of the exercises. Report a problem with the file path, the expected result and an invented example that shows the difference. Leave private records out of public issues.
