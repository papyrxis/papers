# Papyrxis Publications

Books, booklets and standalone articles published by Papyrxis.

This repository owns publication content: document sources, references, figures and project-specific editorial metadata. Reusable tooling belongs in Papyrxis Workspace: https://github.com/papyrxis/workspace.

The intended repository name is papyrxis/publications. This PR does not change GitHub repository metadata; the current URL remains papyrxis/papers until the owner renames it.

## Scope

Included: research papers, standalone articles, books and educational booklets, including English and Persian editions.

Excluded from publication authoring and the local CLI: personal CVs/resumes and personal roadmaps. Roadmap content is removed from this repository. Resume source files remain temporarily in the legacy tree for transfer to a dedicated repository under m-mdy-m. Per the owner's explicit request, CI builds both resume languages as a separate artifact and attaches them only to the rolling latest-pre-release; versioned stable releases remain publication-only.

## Authoring instructions

Use the directory-specific agent instructions before drafting or revising content:

| Content | Instructions | Scope |
| --- | --- | --- |
| Research papers and standalone articles | [papers/AGENTS.md](papers/AGENTS.md) | Research integrity, argument structure, citations, figures, and article builds |
| Books and booklets | [booklets/AGENTS.md](booklets/AGENTS.md) | Learning design, chapter structure, bilingual editions, references, and PDF quality |
| Personal resume sources | [resumes/AGENTS.md](resumes/AGENTS.md) | Person-first positioning, one- or two-page layout, evidence, privacy, and the legacy build boundary |

The resume guide applies only when the owner explicitly requests work on the retained personal sources. The resumes remain outside the publication CLI and local Makefile targets; the owner-requested CI build compiles both language editions and publishes them only in the rolling latest-pre-release.

## Structure

    papers/                 standalone papers and articles
    booklets/               books and booklets, language editions
    configs/papers/         legacy paper metadata
    configs/booklets/       booklet metadata
    scripts/papers.py       publication-specific compatibility commands
    scripts/booklets.py     booklet-specific compatibility commands
    scripts/lib/            publication export adapters and filters
    build/                  generated artifacts; do not edit

Shared Python, LaTeX, logging, process, configuration and release helpers belong in Workspace. Do not copy them into this repository.

## Requirements

- Python 3.10+.
- TeX Live with pdfLaTeX, XeLaTeX, latexmk, Biber and the packages used by each document.
- Pandoc for Markdown export.
- gix for version/branch workflows and psx for repository quality policy.
- m-mdy-m/log.c for native structured logs.
- m-mdy-m/pipeline for CI/CD. GitHub Actions consumes the shared LaTeX toolchain action from Pipeline at a reviewed commit SHA; update the pin deliberately.

## Publishing engine

`workspace.yml` is the schema-v2 source of truth for publication documents and editions. Workspace owns compilation, isolated outputs, the build manifest and PDF verification. The existing paper/booklet scripts remain content adapters: they generate the entry-point TeX and booklet metadata, then delegate compilation to `px`. The bilingual booklet is one document with `en` and `fa` editions. CV generation remains separate from the publication manifest.

`make build` generates entry points, builds every publication edition with the installed Workspace package, and verifies `build/manifest.json`. Workspace is pinned to the published v0.5.1 wheel in `.ci/locks/python-requirements.lock`; no Workspace checkout or submodule is required. `make clean` removes publication outputs while preserving resume artifacts.

## Quick start

    git clone https://github.com/papyrxis/papers.git
    cd papers
    python -m pip install -r .ci/locks/python-requirements.lock
    make list
    make build

Create and build a publication:

    make new-paper SLUG=02-my-article STYLE=academic
    make new-booklet SLUG=02-my-booklet
    make paper PAPER=01-my-paper
    make booklet SLUG=01-my-booklet LANG=fa

## Export targets and CSL

Target differences should be configuration, not repeated build scripts. A target should define only genuine differences: output format, front matter, title/byline policy, bibliography heading, optional Lua filters and optional CSL.

- No global CSL is assumed.
- A target without explicit CSL uses Pandoc's default citation style when cite processing is enabled.
- dev.to and Medium do not attach the IEEE CSL file.
- Targets that need a particular citation style declare only that style.
- Identical CSL files must not be copied into individual publications.

## GitHub dependency graph submission

The dependency-submission workflow is opt-in because GitHub returns HTTP 404 when
Dependency graph is disabled for this repository. It is skipped by default and
runs only when the repository Actions variable
`ENABLE_GITHUB_DEPENDENCY_GRAPH` is set to `true`.

To enable submissions, first enable **Dependency graph** in the repository's
**Settings → Security → Advanced Security**, then add the repository variable
under **Settings → Secrets and variables → Actions → Variables**. Do not use a
secret for this non-sensitive flag. After enabling both, run **Dependency graph**
manually from the Actions tab, or wait for the next push that changes one of the
workflow files listed above. Until both settings are enabled, the job remains
skipped rather than failing every push to `main`.

## CI and releases

The reusable build workflow runs the Pipeline LaTeX preset, builds papers and booklets, and uploads a separate artifact for the English and Persian resumes after validating both as one- or two-page A4 PDFs. The rolling latest-pre-release includes both artifact sets; versioned stable releases consume publication PDFs only.

The rolling pre-release workflow needs a repository Actions secret named `RELEASE_TOKEN` to move its tag when a commit changes files under `.github/workflows/`. Use a fine-grained personal access token scoped to this repository with **Contents: write** and **Workflows: write**, or a classic PAT with `repo` and `workflow` scopes. The workflow uses this token only in its publication job; the build job keeps the default `GITHUB_TOKEN`.

## Migration notes

See docs/REPOSITORY-BOUNDARIES.md. Resume files are intentionally retained until the destination repository under m-mdy-m can be created and the transfer verified. No CV data is deleted by this refactor.

Each published work should carry its own copyright and third-party-material notices. See CONTENT-LICENSE.md.
