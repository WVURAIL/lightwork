# LightWork Memo Series

Numbered memos on building, testing and using small radio telescopes, by Glen Langston and others.

**Who it is for:** teachers, students and citizen scientists who build telescopes, and authors who want to add a memo. A memo reports what its author built or measured. For step-by-step lessons, see [Build a telescope](https://rail.wvu.edu/dspira/start/).

**Where to read it:** [rail.wvu.edu/lightwork](https://rail.wvu.edu/lightwork/)

**Related:** the observing programs of Memos 20, 23, 28 and 32 are in gr-rail, the new version of [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/nsf).

LightWork brings together students, teachers and citizen scientists who design,
build and operate radio telescopes. The name refers to radio light and to
collaboration. Many hands make LightWork.

[Browse the guides by topic](https://rail.wvu.edu/lightwork/) or
[find a memo by number](memos/README.md). The numbered index includes drafts,
superseded guides and announced memos.
To build a telescope from the memos, start with the [cone horn](memos/memo-035-r6.pdf) and its [matching base](memos/memo-036-r7.pdf).

## Resources

- [Elevation axis](templates/elevation-axis/elevation-axis.pdf) and [elevation mount](templates/elevation-mount/elevation-mount-r2.pdf) templates
- [Reference files](reference/): Raspberry Pi notes, clock settings for several telescopes, and two older scripts
- [Milky Way worksheet](worksheets/milky-way-viewpoints.pdf) and [teaching slides](presentations/milky-way-students-and-teachers-r5.pptx)
- [Videos](https://rail.wvu.edu/lightwork/#videos)

## Which repository do you need?

Each part of the lab's telescope projects has a page on the website and a repository:

| You want to | On the website | Repository |
| --- | --- | --- |
| Teach a class with ready activities and worksheets | [For teachers](https://rail.wvu.edu/dspira/teach/) | [cra](https://github.com/WVURAIL/cra/tree/new-site) |
| Learn the subject, from signals to observations | [Course](https://rail.wvu.edu/dspira/course/) | [dspira](https://github.com/WVURAIL/dspira/tree/new-site) |
| Build a horn telescope and observe with it | [Build a telescope](https://rail.wvu.edu/dspira/start/) | [dspira-lessons](https://github.com/WVURAIL/dspira-lessons/tree/new-site) |
| Run the telescope software, or use its GNU Radio blocks | [Telescope software](https://rail.wvu.edu/dspira/software/) | [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site), where the package is called gr-rail |
| Make the telescope's amplifier | [Amplifier](https://rail.wvu.edu/dspira/hardware/) | [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site) |
| Read what other telescope builders made and measured | [LightWork memos](https://rail.wvu.edu/lightwork/) | **This one** |
| See how a search for pulsars works | [Pulsar search](https://rail.wvu.edu/dspira/research-examples/) | [gr-transient](https://github.com/WVURAIL/gr-transient/tree/new-site) |
| Change the website itself | [rail.wvu.edu](https://rail.wvu.edu/) | [rail.wvu.github.io](https://github.com/WVURAIL/rail.wvu.github.io) |

[This picture](https://github.com/WVURAIL/rail.wvu.github.io/blob/main/.github/REPOSITORIES.md) shows how they fit together.

## Two versions

- **`new-site`**, this branch, is the site at [rail.wvu.edu/lightwork](https://rail.wvu.edu/lightwork/). The [lab website](https://github.com/WVURAIL/rail.wvu.github.io) builds it once a day.
- **`main`** is the [original site](https://wvurail.org/lightwork/), with the original index and file names, for readers following earlier citations.

Add a new memo here first; this is the copy that rail.wvu.edu shows. Until the original site closes in July 2028, add it to `main` too.

`git pull` in your old folder does not bring this branch. To get it in a new folder:

```sh
git clone --branch new-site --single-branch https://github.com/WVURAIL/lightwork.git lightwork-new
```

If `git pull` in your old folder says that it found no `master`: that branch is now called `main`. Run these commands there once:

```sh
git branch -m master main
git fetch origin
git branch -u origin/main main
```

For a pull request to this branch, choose `new-site` as the base. GitHub suggests `main`.

## Contributing

Glen Langston opened the series in 2015 with [Memo 000](memos/memo-000-r3.pdf).
See the [contribution guide](CONTRIBUTING.md) for instructions on adding or
revising a memo.
