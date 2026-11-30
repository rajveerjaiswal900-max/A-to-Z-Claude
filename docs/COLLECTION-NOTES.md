# A-to-Z Claude — Collection notes and limitations

This is the official A-to-Z Claude distribution maintained by @rajveerjaiswal900-max. The maintainer curates the aggregate index, package layout, installer, branding, and documentation. Individual bundled components may originate from upstream projects and contributors; their authorship notices and license terms remain applicable. A-to-Z Claude is an independent distribution and is not an official product of the AI providers whose tools may be used with these skills.

## Snapshot summary

The index at `skills_export/README.md` describes this export as a single bundle of **559 Claude skills**, collected from several sources and de-duplicated.

| Category | Count |
|---|---:|
| Public / built-in skills | 8 |
| Example skills | 35 |
| Plugin skills | 210 |
| Uploaded collection | 1 |
| ECC skills | 305 |
| **Total** | **559** |

Additional ECC resources:

| Resource | Count |
|---|---:|
| Agent definition files | 72 |
| Slash-command prompt files | 99 |
| Coding rules / guidelines | 121 |
| Translated documentation copies under `ECC/docs/` | 518 |

The 518 translated documentation copies are not included in the 559-skill total.

## Folder map

- `public/` — general-purpose reference skills.
- `examples/` — example workflows and skills.
- `plugins/` — plugin skills grouped by source or plugin identifier.
- `uploaded/` — the uploaded Taste skill collection.
- `ECC/` — displayed in the A-to-Z Claude catalogue as the Engineering Toolkit; contains upstream engineering skills, agents, commands, rules, hooks, workflows, MCP examples, schemas, manifests, and docs. The ECC path and upstream identifiers are retained for compatibility and attribution.

## Deduplication

Byte-identical files were removed during export. The file `DUPLICATES_REMOVED.tsv` records removed paths and the path of the retained copy.

## Image omissions

Some upstream raster files (PNG, JPG, GIF, WEBP, and ICO) were removed to reduce the export size. The exact list is in `IMAGES_REMOVED.txt`.

This repository's `assets/repository-banner.svg` is a newly created repository banner. It is branding for this collection and does not restore the omitted upstream images.

## Compatibility

Skills are not guaranteed to work in every Claude product or environment. Individual items may depend on:

- a specific Claude product or feature;
- a connected third-party service;
- a command-line program or runtime;
- an API key or account permission;
- a particular operating system or folder naming convention.

Check the instructions inside each skill before installation.

## Security

Treat bundled instructions, scripts, hooks, shell commands, MCP server definitions, and configuration files as code from external sources. Read and review them before use. Do not copy credentials into the repository, and do not overwrite an existing Claude configuration without a backup.

## Licensing and attribution

The repository is an aggregate collection. No single top-level license is declared for every bundled item. Individual source projects may have different terms. Before redistributing or publishing a bundled item elsewhere, locate and follow its original license, attribution, and usage requirements.
