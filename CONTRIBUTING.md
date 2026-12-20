# Contributing to LightWork

Read [Memo 000](memos/memo-000-r3.pdf) for the scope of the series.
Keep the assigned memo number, authors and revision history. Give a revised PDF
a new filename and keep existing downloads available at their original paths.

LightWork has two copies, one per branch. Add a new memo to both.

- **`main`** is the original site at [wvurail.org/lightwork](https://wvurail.org/lightwork/).
  Add the PDF to `memos/` and a numbered line to `README.md`, as before. Use a
  relative link such as `memos/LightWorkMemo038-r1.pdf`, not one starting with `/`.
- **`rail-wvu-edu`** (this branch) is the copy at [rail.wvu.edu/lightwork](https://rail.wvu.edu/lightwork/).
  Follow the steps below.

## Adding a memo to this branch

1. Add the PDF to [memos](memos/) and edit [the catalog](_data/memos.yml).
   Use a nearby entry as a guide. Include a short description of what the reader
   can build, measure or learn.
2. Run **python3 scripts/build_memo_index.py** and include the generated
   [numbered index](memos/README.md) in the change.
3. Run the checks below from the repository root. Use Python 3, Ruby 3.3 and
   Bundler with the locked dependencies installed.

~~~sh
python3 scripts/build_memo_index.py --check
python3 -m unittest discover -s tests
JEKYLL_ENV=production bundle exec jekyll build --baseurl /lightwork
python3 scripts/publish_assets.py --site _site
python3 scripts/check_site.py --site _site --baseurl /lightwork
~~~

GitHub Actions runs the same checks on every push to this branch and on every
pull request.

## Publishing

The [lab website](https://github.com/WVURAIL/lab-website) pins a reviewed commit
of this branch in its build workflow and copies the build to rail.wvu.edu/lightwork,
with current downloads and any older names cited by the site or its PDFs. A new
memo appears there when that pin moves to a commit that includes it.
GitHub Pages publishes `main` to wvurail.org/lightwork directly.
