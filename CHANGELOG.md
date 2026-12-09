# Changelog

## Unreleased

- **Sentence splitting fixed.** `Dr.`, `Mr.`, `e.g.`, `U.S.` and single initials no longer end a sentence (a 2-sentence text used to count as 5, which inflated every per-sentence figure, produced fake "uniform runs" and skewed the opener percentages). A closing quote or bracket stays with its sentence. Headings and list items are separate sentences instead of being glued to the next paragraph.
- Added `demo/` (`python demo/run_demo.py` scans an unedited draft and an edited one: HIGH, then LOW), regression tests and a GitHub Actions workflow.
- Links: install and clone commands point to this repository; links to the original author's other projects were removed. The CC BY-SA attribution to Wikipedia's "Signs of AI writing" and to blader/humanizer in `NOTICE.md` and the README is required by those licences and stays.
