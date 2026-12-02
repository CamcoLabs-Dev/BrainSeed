# Potential desktop interface

Second Brain RC, a Claude-installed Mac app, is the reference for a potential local BrainSeed interface. The source below records how it combines a Work/Personal switch, a 3D overview, task lists, and navigation from a task to its Markdown note. Evaluate the workflow after the current pilot provides evidence of a recurring need. [BrainSeed roadmap](../../ROADMAP.md)

## What to validate

- **Work and Personal.** Let the user map each view to folders in the selected notes directory and set rules per view, such as showing overdue work follow-ups and personal routines. Evaluate the mapping with existing notes and folders.
- **Today.** Group open checkboxes by due date, jump to the source note, and mark or reopen a task in place.
- **Notes.** Browse the existing folder tree, use BrainSeed's bounded search to jump to a cited result, and open and edit Markdown. Keep notes and tasks in the user's files. Detect a file change between opening and saving and let the user reload or resolve it before overwriting.

A later pilot can ask someone to find a task, complete it, reopen it, and edit the source note without help. Verify the changes in the original Markdown, including a stale-edit case.

## Archived source

These source files are stored as plain text in the repository checkout. They are a reference for adaptation, with their original integrations still visible in the code.

| File | What it preserves |
| --- | --- |
| [index.html.txt](index.html.txt) | HTML, CSS, and JavaScript for the 3D brain, navigation, task list, note drawer, and commands sent to the Claude desktop bridge |
| [snapshot.py.txt](snapshot.py.txt) | Python adapter for reading vault data, invoking the original search and integrations, and completing a task in its source note |

Source: `tools/brain-app/` in the project owner's Second Brain RC repository at commit `cc5aaa2629954bd404ef68aae07ebc68a83da4f6`. The archive omits the desktop permission manifest and historical commercial figures. It substitutes neutral vault labels, paths, and personal category examples. It contains no vault files, app session data, or credentials.

The original app previews notes and opens them in an external editor. Its task completion workflow also invokes a project-specific publishing script. For a future adaptation, use a user-selected folder and a local read/write interface with explicit save actions. Keep the Claude bridge, publishing, and business connectors outside the generic interface and BrainSeed core.

The archived HTML includes external URLs for its original libraries and fonts. [Dependency attribution](../third-party.md#desktop-interface-reference)
