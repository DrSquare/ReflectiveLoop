# ReflectiveLoop research dashboard

A static browser-native research explorer. The only public data inputs are
the admitted manifest, each corresponding exact PDF's existence, and the
public source and paper wiki notes. Pending, agenda, logs and local qmd
state are not included in the deployed output. The dashboard search is a
browser keyword filter, not remotely hosted qmd. qmd stays on the device.

## Topic classification

The reviewed classification in topics.json assigns each paper one primary
topic (dominant mechanism or main research contribution), an adaptation
mode (frozen, trained, mixed or unknown), and overlapping tags.
Counts are paper counts, not evidence that one mechanism outperforms
another. New unclassified admitted papers surface immediately in the
Classification pending group; during each ingestion, review the paper's
primary mechanism and fill the mapping, including its actual adaptation
mode. Do not make claims from titles alone.

## Build and deploy

Run from the repository root:

    python dashboard/build.py

Open dashboard/dist/index.html from a local file or serve dashboard/dist.
Netlify settings are in the root netlify.toml: build command
python3 dashboard/build.py, publish directory dashboard/dist. Import
DrSquare/ReflectiveLoop from GitHub and choose main for production so
admitted paper updates rebuild the site automatically.
The generated site is static, uses no secrets or backend, and contains
no PDFs or unpublished drafts. Links point to pinned PDFs and GitHub
wiki notes. Saved paper IDs are local browser storage only.
