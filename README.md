# PDF to Keynote

[**Download PDF to Keynote for Mac**](https://github.com/pubino/pdf-to-keynote/releases/latest/download/PDF.to.Keynote.shortcut) · [Release notes](https://github.com/pubino/pdf-to-keynote/releases/latest) · [Inspect the five actions](PDF%20to%20Keynote.plist)

Make a Keynote presentation from a PDF using Apple Shortcuts. Each page becomes one image on its own slide. You can add notes, shapes and text in Keynote. The original text and graphics stay together as a single image.

## Install

1. On a Mac with Shortcuts and Keynote installed, download the signed `.shortcut` file above. No developer tools are needed.
2. Double-click the file, review the actions and choose **Add Shortcut**. If the name contains dots, you can rename it **PDF to Keynote**.
3. If Shortcuts blocks the AppleScript actions, review the [source](PDF%20to%20Keynote.plist) first. If you trust it, enable **Shortcuts → Settings → Advanced → Allow Running Scripts**. On first use, allow access to the selected PDF and permission to control Keynote when prompted.

## Convert a PDF

1. Run the shortcut in Shortcuts and select one PDF. You can also select a PDF in Finder and choose **Quick Actions → PDF to Keynote** if enabled.
2. **Keep the new presentation in front** until conversion finishes. The shortcut adds each page to Keynote’s front document. Switching presentations can put pages in the wrong deck.
3. Use the blank first slide for a title or delete it. Choose **File → Save** in Keynote to keep the new presentation.

For example, a 12-page PDF produces 13 slides including the blank first slide. The shortcut uses a 2048 × 1536 canvas. It works best with 4:3 slides. Check the fit of widescreen or portrait pages before presenting.

The conversion runs locally. The workflow uses the **White** theme and **Blank** layout by name, so other Keynote languages may require editing those names. Tested on macOS 27.3 with Keynote 16.0. The AppleScript actions require a Mac.

## Development

See the [build and release guide](docs/release.md) to validate the source, sign the shortcut for anyone or check a downloaded release.
