# Tag Audit for Anki

## Use Case
I needed a way to quickly see which tags were used in a selection of notes, and exclude notes which have certain tags.

Specifically this was to see which notes in added:1 were already tagged, and which still needed processing. Also useful for checking if I accidentally put incorrectly tagged cards in the wrong deck, or when bulk tagging I had tagged some notes twice with different topics (it happens sometimes when selecting multiple notes from a list, I use the mark function to distinguish processed notes but accidents happen).

Adding the 'Include' mode was based on a scenario where I was narrowing down the notes to a book_chapter_tag, then I wanted to jump to just one topic_tag within that selection and had no way to do it quickly.

## Features

- **Visual Tag Summary**: Displays all tags across your selected notes, sorted alphabetically with note counts.
- **Exclude & Include Filtering**: Click a tag to remove matching notes from your browser selection (**Exclude mode**), or toggle **Include mode** to keep only notes with that tag. Updates the browser search live.
- **Smart Tag Abbreviation**: Toggle **Abbreviate tags** to shorten nested hierarchical tags (e.g., `Medical::Pathology::Cardiology` becomes `Medical::(...)::Cardiology`). Hover over any tag to see its full name.
- **Custom Shortcut**: Rebind the default `Ctrl+Shift+T` shortcut to any key combination.

## Usage

1. Open the **Anki Browser** and select a group of cards/notes.
2. Go to **Notes** > **Tag Audit**, or press `Ctrl+Shift+T` (default).
3. In the Tag Audit window:
   - Toggle between **Exclude mode** and **Include mode** at the top.
   - Check or uncheck **Abbreviate tags** to toggle hierarchical shortening.
   - Click any tag to filter the current browser selection.

## Configuration

Open **Tools** > **Add-ons**, select **Tag Audit**, and click **Config** to customize your keyboard shortcut and default settings. Changes made to **Abbreviate tags** and **Exclude/Include mode** inside the popup are also saved automatically.

## Changelog

### 1.1.0
- Added **Exclude mode / Include mode** toggle to either filter out or isolate notes containing clicked tags.
- Added support for setting a custom keyboard shortcut.
- Added a graphical configuration dialog.

### 1.0.0
- First release