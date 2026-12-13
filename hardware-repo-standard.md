# Hardware repository standard

This describes how a Perspective Amplification hardware repository is laid out and documented. It applies to every `The...` pedal repository in the GitHub organisation and, with the differences noted in its `AGENTS.md`, to other hardware such as test equipment and platforms. Companion firmware and software follow the [software repository standard](software-repo-standard.md); how repositories relate is in [project families](project-families.md). Start a new one from the [`template-pedal`](https://github.com/perspective-amplification/template-pedal) template repository.

## Principles

- One repository per pedal. Earlier revisions are tags or releases, not separate repositories.
- A repository holds design files and their documentation only. Website content lives in the website repository, which links to these repositories.
- Source files are the truth. Exports are regenerated, not edited.

## Names

- Repository: `The` plus the pedal name, in CamelCase (`TheBeast`, `TheVortexDrive`).
- EasyEDA project: the pedal name, without "The" (`Beast.eprj2`, `Vortex Drive.eprj2`). A repository may hold more than one project where the pedal has variants.

## Layout

```
AGENTS.md
README.md
LICENSE
.gitignore
.gitattributes
hardware/        EasyEDA Pro project(s)
mechanical/      Legend.dxf, drilling templates and other mechanical sources
docs/
  circuits/      documentation schematic sources (.schematic), SPICE netlists
  design/        design notes (README.md)
  reference/     README.md indexing third-party documents
assets/          exported images (SVG, PNG)
sim/             optional: SPICE scripts, models and results
```

Do not keep project files or `Legend.dxf` in the repository root.

## Required files

- `LICENSE`: the CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S-2.0), unmodified. The text is the SPDX copy of CERN-OHL-S-2.0 and is already in `template-pedal`.
- `README.md`: description, repository layout table and the licence notice from the template, with the copyright year and source location filled in.
- `AGENTS.md`: from the template. It links to this standard and repeats the essential rules.
- `.gitignore` and `.gitattributes`: from the template. Add entries for anything specific to the pedal, such as generated files.

## Design sources and exports

- Treat `*.eprj2`, `*.eprj`, `*.schematic`, `*.dxf` and `*.scad` as design sources. `.eprj2` files are SQLite databases; read them read-only.
- Documentation schematics are drawn from `docs/circuits/*.schematic` and exported to `assets/` under the same base name. Never hand-edit an exported SVG.
- Generated files (for example SPICE netlists produced by `sim/run_sim.py`, or STL files made from a `.scad`) are not edited by hand. Commit them only if they are small and useful; otherwise ignore them.
- Documentation schematics and the PCB project can differ. Compare before quoting values and record differences under "Known differences" in `docs/design/README.md`.

## Third-party material

- Do not commit third-party datasheets, manuals, articles or service documents. Keep them locally, ignore them in `.gitignore` (`docs/reference/*.pdf` covers the standard location) and list them in `docs/reference/README.md` with their source.
- Patents and other documents that may be redistributed can be committed. Say so in the README.
- Check the licence of any third-party material before adding it.

## Writing

- British English.
- Do not invent component values, measurements or behaviour. Say where a value comes from, and keep the values of an original circuit distinct from those of this design.
- Mark anything unconfirmed with *[Check: ...]* so it can be found and resolved.
- Design notes start by stating what they were taken from and when, and whether figures are calculated, simulated or measured.
- Use relative links within a repository, and keep images in `assets/`.

## Version control

- Release revisions as tags or GitHub releases, for example `v2.0`, rather than as copies of the design.
- Commit or push only when asked, when an agent is working in the repository.
- Do not commit backups (`*_backup/`, `*.eprj_backup`), working copies, zip archives or logs.

## Starting a new pedal

1. Create the repository from the `template-pedal` template, named `The<Name>`, and clone it.
2. Or, if the repository already exists, copy the contents of `template-pedal` into it. Replace the `{{...}}` placeholders and fill in the `[Check: ...]` notes.
3. Put the project in `hardware/` and the legend in `mechanical/`.
4. Add documentation schematics to `docs/circuits/` and their exports to `assets/`.
5. Run `python check_repo.py <path to repository>`.

## Moving a legacy design

When copying a design from an older folder:

- Copy the current project file, the legend and any mechanical sources.
- Leave behind backups, working copies, earlier revisions, generated files and third-party documents. Index the third-party documents in `docs/reference/README.md`.
- Do not carry over a README without checking it describes this pedal.
- Replace any CC0 `LICENSE` with the CERN-OHL-S text. Earlier revisions already published as CC0 remain CC0; say so in the README.
- Rename files to follow the naming above.

## Changing this standard

Change it here first, then bring the pedal repositories into line, running `check_repo.py` on each. If the template changes, update `template-pedal` too, and if the essential rules in its `AGENTS.md` change, update the `AGENTS.md` in each repository.
