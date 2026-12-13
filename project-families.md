# Project families

Some projects are a single repository. Others are several repositories that belong together. This describes the shapes, and how companion repositories are named, linked and versioned.

## Shapes

| Shape | What it is | Example |
|-------|------------|---------|
| Standalone hardware | One repository holding a board, such as a pedal. Nothing else is needed to build it. | The Beast |
| System | Hardware, firmware and host software developed together and joined by a protocol. A change to one often forces a change to the others. | ValveTester |
| Platform | Reusable hardware with firmware applications on top, and perhaps a control application. The hardware does not depend on one firmware, and several applications can run on it. | The Daisy platform |

## Repositories

- One repository per component: hardware, firmware and host software are separate repositories with their own licences (hardware CERN-OHL-S, code GPL-3.0-or-later).
- Do not link your own repositories together as submodules. Link them from each README, with a compatibility table, and use tags to record versions. Submodules are for pinned third-party dependencies inside a firmware or software repository (see the [software standard](software-repo-standard.md)).
- Names: hardware keeps the project name (`ValveTester`, `TheBeast`); firmware is `<Name>Firmware`; host software is `<Name>Software`. Where a platform has several firmware applications, name each repository for the application.
- On disk, repositories can sit wherever suits the working folders. They do not need to be siblings, but an `AGENTS.md` that refers to another repository by relative path must say where it expects it.

## The README companion table

Every repository in a family has a "Companion projects" table in its README:

| Project | Contents | Tested with this repository |
|---------|----------|-----------------------------|
| link | one line | version, tag or commit |

Update it when a release is tagged.

## Interface contracts

Where components talk to each other (a serial protocol, a MIDI map, a file format), the contract is one versioned document.

- It lives in the repository on the device side (normally the firmware), under `docs/`.
- The other repositories link to it and do not copy it.
- A change to the contract is made in that document first, and the affected repositories are updated and tagged together.
- Each repository's `AGENTS.md` says that protocol changes need coordinating, and names the document.

## Versions and releases

- Tag releases in each repository (`v1.0`). Use the companion table, not a shared version number, to record which versions work together.
- A platform's hardware revision and its firmware versions are independent: record which firmware versions support which hardware revisions.
