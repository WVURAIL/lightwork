# Contributing to LightWork

Read [Memo 000](memos/memo-000-r3.pdf) for the scope of the series.
Keep the assigned memo number, authors and revision history. Give a revised PDF
a new filename and keep existing downloads available at their original paths.

1. Add the PDF to [memos](memos/) and edit [the catalog](_data/memos.yml).
   Use a nearby entry as a guide. Include a short description of what the reader
   can build, measure or learn.
2. Run **python3 scripts/build_memo_index.py** and include the generated
   [numbered index](memos/README.md) in the change.
3. Run the checks below from the repository root. Use a full Git checkout,
   Python 3, Ruby 3.3 and Bundler with the locked dependencies installed.

~~~sh
python3 scripts/build_memo_index.py --check
python3 -m unittest discover -s tests
JEKYLL_ENV=production bundle exec jekyll build --baseurl /lightwork
python3 scripts/publish_assets.py --site _site
python3 scripts/check_site.py --site _site --baseurl /lightwork
python3 scripts/standalone.py --site _site
~~~

GitHub Actions publishes the standalone site from main. The last command
restores the originals listed in [the publication manifest](docs/standalone-files.json)
from their pinned Git revision. Leave these historical files unchanged.

The [university site](https://github.com/WVURAIL/rail.wvu.github.io) pins a
reviewed LightWork commit in its build workflow. It uses the build before the
last command and copies current downloads and any older names cited by the
site or its PDFs. Update that pin separately after checking the standalone site.

## Dependency updates

[Automatic merging](.github/workflows/dependabot-merge.yml) covers signed
Dependabot minor and patch updates after **Validate memos** passes on the
current main branch and PR revision. Deployment is skipped on pull requests.
A successful automatic merge starts a fresh standalone Pages build on main.

Add the label **hold**, **do not merge** or **no-automerge** before the build
finishes to keep a PR open. Review major and ambiguous updates manually.
If main changes during a build, refresh the PR and test it against the new base.
