# Archive of the lightwork-memos repository

`WVURAIL/lightwork-memos` held the current LightWork memos until December 23, 2026.
They are now on the `new-site` branch of `lightwork`.

This commit keeps the repository's complete history, 113 commits, with its branches and pull requests.
Ordinary clones do not download it. To get all of it (about 290 MB):

```sh
git init lightwork-memos-archive
cd lightwork-memos-archive
git fetch https://github.com/WVURAIL/lightwork.git refs/archive/lightwork-memos/2026-12-23
git log FETCH_HEAD
```

| File | What it is |
| --- | --- |
| `pull-requests.json` | The pull requests, with their texts |
| `commit-ids.txt` | Which commit here is which original commit. The files are identical. An email address was replaced, which gives a commit and all later ones new IDs. Commits that are not listed kept theirs |

## Browse the files

| Branch or pull request | Its files |
| --- | --- |
| `main` branch | [9aeb5c9](https://github.com/WVURAIL/lightwork/tree/9aeb5c999b1e0efb62e80596c9786cd4a9840012) |
| Pull request 1: Point the guides and checks at this repository | [3a1f92c](https://github.com/WVURAIL/lightwork/tree/3a1f92c6c5eadbd2b0f80ad489d9e876e506b71b) |
| Pull request 2: Link this repository in the footer | [c661a5e](https://github.com/WVURAIL/lightwork/tree/c661a5e64db39d3c05055b1f9aba3bb565264a7b) |
| Pull request 3: Link Glen Langston's observing programs | [8c641c4](https://github.com/WVURAIL/lightwork/tree/8c641c4c11a186e138af7c052ea12aa6c5cd59c6) |
| Pull request 4: Point to gr-rail for the observing programs | [5f85ef5](https://github.com/WVURAIL/lightwork/tree/5f85ef5c56feb285362d82efe7ec2706db0a76ca) |
