# Contributing to LightWork

Read [Memo 000](memos/memo-000-r3.pdf) for the scope of the series.
Keep the assigned memo number, authors and revision history. Give a revised PDF
a new filename and keep existing downloads available at their original paths.

LightWork has two copies, on two branches of this repository. Add a new memo to `new-site` first, because rail.wvu.edu shows that copy.
The original site stays open until July 2028, so add the memo to `main` too. If this takes too long, email the PDF to [rail@wvu.edu](mailto:rail@wvu.edu).

- **[main](https://github.com/WVURAIL/lightwork)** is the original site at [wvurail.org/lightwork](https://wvurail.org/lightwork/).
  Add the PDF to `memos/` and a numbered line to `README.md`. Use a
  relative link such as `memos/LightWorkMemo038-r1.pdf`, not one starting with `/`.
- **[new-site](https://github.com/WVURAIL/lightwork/tree/new-site)** (this branch) is the copy at [rail.wvu.edu/lightwork](https://rail.wvu.edu/lightwork/).
  Follow the steps below.

## Adding a memo here

This can all be done on the GitHub website. Check that the branch menu shows
`new-site`, not `main`.

1. Open [memos](memos/) and use **Add file > Upload files** to add the PDF. Use
   the same file name on both branches.
   The check of this upload fails until step 2 is done. That is expected.
2. Open [the catalog](_data/memos.yml), select the pencil icon, and add an
   entry at the end. Copy a nearby entry and change its fields:

   ~~~yaml
   - number: 38
     topic: "Amplifiers and measurements"
     title: "Title of the memo"
     note: "One sentence on what the reader can build, measure or learn."
     file: "memos/file-name.pdf"
     status: active
   ~~~

   The topics are "Build a telescope", "Amplifiers and measurements",
   "Observe and analyze" and "Experimental projects". Indent the lines under
   `- number:` by two spaces.

A GitHub Actions run then regenerates the [numbered index](memos/README.md)
and checks the site. Its result appears next to the commit on GitHub.

## Revising a memo here

1. Upload the new PDF to [memos](memos/) under a new name, for example `memo-035-r7.pdf`.
   Leave the earlier PDF there, so that links to it keep working.
2. In [the catalog](_data/memos.yml), change the memo's `file:` line to the new name.

On `main`, upload the same PDF and change the link in `README.md`.

## Checking a change locally

Run these from the repository root with Python 3, Ruby 3.4 and Bundler with the
locked dependencies installed:

~~~sh
python3 scripts/build_memo_index.py
python3 -m unittest discover -s tests
JEKYLL_ENV=production bundle exec jekyll build --baseurl /lightwork
python3 scripts/publish_assets.py --site _site
python3 scripts/check_site.py --site _site --baseurl /lightwork
~~~

## Publishing

The [lab website](https://github.com/WVURAIL/rail.wvu.github.io) builds this
branch once a day, at 09:17 UTC, and copies it to rail.wvu.edu/lightwork with
current downloads and any older names cited by the site or its PDFs. A new memo
appears there within a day. If a check fails, rail.wvu.edu keeps the previous
version. GitHub Pages publishes `main` to wvurail.org/lightwork directly.
