# Build and release

The XML [workflow](../PDF%20to%20Keynote.plist) is the source of truth. Edit it directly. The build needs no copy of the original Shortcuts library, personal files, environment variables or project secrets.

## Check a fresh checkout

Use Git, Make and uv 0.13.16. The setup target provisions Python 3.14 and installs the locked development tools into `.venv`. Linux CI runs these commands on Ubuntu 24.04.

```sh
git clone https://github.com/pubino/pdf-to-keynote.git
cd pdf-to-keynote
make setup
make check
```

The checks run Ruff, mypy and unittest. Use Python’s plistlib XML formatting with key order preserved and LF line endings for the AppleScript strings.

## Sign on a Mac

Use a Mac with Shortcuts, Keynote and the Xcode Command Line Tools. The release was built on macOS 27.3 with Keynote 16.0. Review the XML before signing. Apple’s public signing service requires network access. No separate signing certificate is stored in this repo.

```sh
make sign
```

This checks the source, builds `build/unsigned.shortcut` with plutil, then uses `shortcuts sign --mode anyone` to produce **build/PDF to Keynote.shortcut**. Only distribute the signed file. Run `make verify` to recheck it without signing again.

The verifier uses the embedded public key and macOS archive tools to read the signed payload, compares the actions and settings with the source, and compiles both scripts. Shortcuts checks trust at import. The signer derives the display name from the file name and can add an empty parameter dictionary to the file picker. A new signature changes the file checksum.

Before release, open the signed file in Shortcuts on a test Mac. Avoid replacing an existing copy. Run it on a two-page 4:3 PDF with distinct pages and keep the new deck in front. Expect a blank first slide followed by the two page images in order. Check the slide dimensions and save a test copy.

## Publish

Use an authenticated GitHub CLI (tested with gh 2.107.0) with release access. Start from the clean, reviewed commit on main after CI passes. Update the version and the release notes for each release. For the first release, the commands are

```sh
git tag -a v1.0.0 -m 'PDF to Keynote 1.0.0'
git push origin v1.0.0
gh release create v1.0.0 'build/PDF to Keynote.shortcut' --verify-tag --latest \
  --title 'PDF to Keynote 1.0.0' --notes-file build/notes.md
gh release download v1.0.0 --pattern PDF.to.Keynote.shortcut --dir build/download
cmp 'build/PDF to Keynote.shortcut' build/download/PDF.to.Keynote.shortcut
.venv/bin/python tests/verify_mac.py build/download/PDF.to.Keynote.shortcut
```

Prepare `build/notes.md` with installation instructions, limitations and the checksum from `make sign` before publishing. Keep the asset name stable for the README link. GitHub substitutes dots for spaces.
