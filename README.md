# T3 Code Arc

A theme for [T3 Code](https://github.com/pingdotgg/t3code). It keeps the stock colors and reworks the sidebar: pinned threads become a grid of small tiles, and a thread's state is a small dot instead of a word.

One JSON file, no fork. Built only on T3 Code's theme system.

<img src="media/sidebar.png" alt="Sidebar with a grid of pinned tiles above three finished threads. Text is pixelated." width="334">

## Pinned threads

- **Tiles.** Pinned threads sit in a three-column grid. Each tile shows its project icon, the thread title as a tiny tag along the bottom, and the current provider (Claude, Codex, Antigravity…) as a small grey icon in the corner. On hover, the icon takes its account's color. With one or two pins, the tiles widen to fill the row.
- **Status dot.** The top-right corner of a tile shows what its thread is doing:

  | Dot | Means |
  | --- | --- |
  | Blue, fading in and out | Working |
  | Green | Done |
  | Amber with a pulsing ring | Waiting for your approval |
  | Indigo with a pulsing ring | Waiting for your answer to a question |
  | Grey, fading in and out | Waiting on another thread or on background work |
  | Grey, pulsing | A terminal process is still running |

- **Order.** Tiles follow T3 Code's own pin order, so a new pin goes first. While you drag a thread, the tiles unfold into compact rows so you can see where it will land, then fold back into the grid.

## Thread rows

- A blue dot field replaces the spinner and the "Working" label. An orbiting 3×3 ring replaces "Waiting"; the timer stays.
- The provider icon takes its account's color instead of showing the initials badge. Accounts without a color keep the badge. Only the current provider's icon is shown, not the ones it handed off from.
- Threads with no project get a dot "T" as their icon: grey when idle, blue dots while working, green when done.

## Notifications

- They sit at the top of the window, left of the panel buttons, and are only as wide as their content.
- A status dot replaces the type icon: green for success, red for an error, blue for info or loading, and amber with a pulsing ring for a warning.
- Thread notifications ("Thread completed", "Approval needed"…) show just the thread's name, with a small arrow button to open it.
- New ones fade and drop in. One that times out stays about 3 seconds longer before it fades; closing it yourself is instant. The close button shows only on hover.

## Smaller fixes

- The Snooze, Settle and Wake buttons have a visible surface and no tooltips.
- Usage rows are tinted instead of showing a bar, and the usage tooltip's reset line is shorter.
- The composer's stop button uses the text color instead of red.
- "MCP server needs a sign-in" notices are hidden from chats. Sign in from `/mcp` or claude.ai instead.

Light and dark mode both use the stock T3 Code colors.

## Animations

The exact SVGs the theme uses, colored for preview.

| Working | Waiting | No project: idle | No project: done |
| :---: | :---: | :---: | :---: |
| <img src="media/working.svg" alt="Blue dot field" height="60"> | <img src="media/waiting.svg" alt="Orbiting 3x3 ring" height="60"> | <img src="media/no-project-idle.svg" alt="Grey dot T" height="60"> | <img src="media/no-project-done.svg" alt="Green dot T" height="60"> |

## Install

1. Download [`t3-arcnet.json`](https://raw.githubusercontent.com/baseddesigner/t3code/main/t3-arcnet.json).
2. In T3 Code, open **Settings → Appearance**, choose **Create theme**, and import the file.
3. Pick **T3 Code Arc**.

To publish it from a T3 Code server to every client connected to it, save the file as `~/.t3/userdata/themes/t3-arcnet.json` on the server and run `t3 theme set t3-arcnet`.

## Notes

- Tested on T3 Code Nightly `0.1.14-nightly.20261203.5664`.
- T3 Code has no stable hooks for most of what this theme changes, so it relies on the app's internal markup. An update can break a piece of it. If something looks off, open an issue.
- Unofficial. Not affiliated with T3 Code or Ping Labs.

## License

MIT
