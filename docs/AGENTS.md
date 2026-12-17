# Repository Map

## Overview

PDF to Keynote is a macOS shortcut. It creates a blank Keynote deck, splits one PDF and adds each page as an image.

## Architecture & Module Boundaries

- `PDF to Keynote.plist` is the editable workflow, including both AppleScript actions.
- `Makefile` builds and signs locally. Generated files stay under `build/`.
- `tests/test_workflow.py` checks structure on Linux and macOS. `tests/verify_mac.py` checks the signed payload and compiles its scripts on a Mac.

## Key Invariants

- Keep the PDF local. Never interpolate user input into executable code.
- Preserve action references, the initial blank slide and 4:3 geometry unless intentionally changing behavior. The page loop targets the front document, so keep the warning in the README.
- Review the complete plist before signing. Never commit a library database, private PDF or signed build.

## Deeper Docs

See [installation and usage](../README.md) and [build and release checks](release.md).

## Out of Bounds

Do not write to the Shortcuts database or replace the installed shortcut during automated checks. Use local macOS tools for signing and Keynote tests.
