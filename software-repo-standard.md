# Software repository standard

This covers firmware (for a microcontroller) and host software (a desktop or browser application) in the Perspective Amplification organisation. For hardware, see the [hardware standard](hardware-repo-standard.md); for how repositories relate, see [project families](project-families.md).

## Licence

- Firmware and software are licensed GPL-3.0-or-later. `LICENSE` is the unmodified GNU General Public License version 3 text.
- Put this at the top of each source file: `SPDX-License-Identifier: GPL-3.0-or-later`, with a copyright line (`Copyright (c) <year> Oliver Gardiner`).
- Third-party code keeps its own licence. List every vendored or linked dependency, with its licence and the version or commit used, in `docs/third-party.md`. Check a licence is compatible with GPL-3.0-or-later before adding the dependency.
- An exception to GPL-3.0-or-later needs a stated reason in the README and `AGENTS.md`.
- Hardware design files in the same project are CERN-OHL-S-2.0 in their own repository.

## Names

`<Name>Firmware` for firmware, `<Name>Software` for host software. For a platform with several applications, name each repository for the application.

## Layout

```
AGENTS.md
CLAUDE.md        stub that imports AGENTS.md (see Documentation)
README.md
LICENSE
.gitignore
.gitattributes
docs/
  design/        architecture, interface contracts, build and validation
  reference/     README.md indexing third-party documents
  third-party.md dependencies, versions and licences
src/ include/    source (or the layout the toolchain expects)
dependencies/    vendored or submodule third-party libraries
test/            tests, where they exist
roadmap.md       proposed work, kept apart from current behaviour
```

Build output (`build/`, `build-*/`) is ignored. Do not commit compiled files, installers, IDE settings or machine-specific paths.

## Dependencies

- Pin third-party libraries at known commits, as submodules in `dependencies/` or through the toolchain's package manager. Record them in `docs/third-party.md`.
- Do not edit vendored code for routine work.
- Remove submodule entries that are no longer used from `.gitmodules` and from `.git/config`.
- Do not commit fonts, tools, installers or other files you do not have the right to redistribute. Index them in `docs/reference/README.md` if they are needed.

## Documentation

- `docs/design/` records how the system works now. Keep proposals in `roadmap.md` and do not describe them as implemented.
- Read executable code before trusting comments; comments and old READMEs go stale. Fix the document when you find the mismatch.
- The README has a build section, a licence section and a "Companion projects" table.
- There is one agent guidance file, `AGENTS.md`, so the guidance stays tool-agnostic. The only other agent file allowed is a `CLAUDE.md` stub for tools that look for that name. It points at `AGENTS.md` and adds nothing of its own; do not restate guidance in it.
- British English.

## Interfaces and hardware

- The interface contract (serial protocol, MIDI map and so on) is one versioned document, kept in the firmware repository and linked from the others.
- Keep hardware-specific values, such as pin maps and scaling constants, in one place and say where.
- Do not flash firmware, open a serial connection, run sweeps or otherwise operate hardware as an incidental check. Such actions can change or damage the device and need explicit scope.

## Web applications

A browser application follows the [web app style standard](webapp-style/webapp-style-standard.md): use `pa-tokens.css` for colour, type, spacing and components, and the brand marks from the website repository's `assets/logo/`. Self-host fonts; make no third-party requests for them.

## Build and validation

- Say how to build each variant, and build all affected variants when shared code changes.
- Report the commands actually run, and distinguish build checks, simulator or host tests, and checks on real hardware. Never report a hardware check that was not performed.
- Do not claim tests exist when they do not. Add focused host tests for pure logic where practical.

## AGENTS.md essentials

Each repository's `AGENTS.md` links to this standard and repeats these rules:

- Do not edit vendored `dependencies/` or generated output for routine work.
- Do not flash, connect to or operate hardware unless asked.
- Do not invent values, behaviour or test results; check the code, and say when something is unverified.
- Keep interface changes coordinated across repositories, and update the contract document.
- Keep design documents aligned with changes; keep proposals in `roadmap.md`.
- Licence is GPL-3.0-or-later; keep `LICENSE` unmodified and preserve copyright notices.
- Web applications follow the web app style standard and use `pa-tokens.css`.
- British English. Commit or push only when asked.

## CLAUDE.md stub

Use this exact content, so the shared guidance lives only in `AGENTS.md`:

```
# Agent guidance

See [AGENTS.md](AGENTS.md), the single source of agent guidance for this repository. Do not add instructions here.

@AGENTS.md
```
