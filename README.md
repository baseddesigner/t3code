# T3 Arcnet

A theme for [T3 Code](https://github.com/pingdotgg/t3code) that keeps the stock look and reworks the sidebar: pinned threads become tiles, and thread status is shown with small dot animations instead of words.

One file, no fork. Built only on T3 Code's theme system.

<img src="media/sidebar.png" alt="Sidebar with three pinned tiles and a finished thread" width="385">

## What changes

- **Pinned tiles.** Pinned threads sit in a three-column grid of project-icon tiles. With one or two pins, the tiles widen to fill the row.
- **Tile labels.** With three or more pins, each tile has its project icon in the top-left corner, its thread's title as a tiny, faint tag along the bottom, cut to the tile's width, and the thread's current provider (Claude, Codex, Antigravity…) as a small greyscale icon in the bottom-right corner. On hover the icon takes its account's color (the color of its badge, such as "LP"), or the logo's own color for an account without one.
- **Pin order.** The grid follows T3 Code's own pin order, so a new pin goes first.
- **Reordering.** While you drag a thread, the pinned tiles unfold into compact rows, and the app's own animation shows where it will land. They fold back into the grid when you drop it.
- **Working.** A blue dot field replaces the spinner and the "Working" label. On a pinned tile, a blue dot in the corner fades in and out while the thread works.
- **Done.** A pinned tile gets a small green dot in its corner when its thread is done.
- **Blocked on you.** A pinned tile whose thread is waiting for an approval gets an amber dot with a pulsing ring in its corner. A thread waiting on an answer to a question gets the same in indigo.
- **Terminal running.** A pinned tile whose thread isn't working but still has a terminal process running gets a pulsing grey dot in the same corner. The green done dot takes priority.
- **Waiting.** When a thread is waiting on another thread or on background work, an orbiting 3x3 ring replaces the "Waiting" label. The timer stays. On a pinned tile, a grey dot fades in and out in the corner, like the blue working dot.
- **Threads with no project.** Their icon is a dot "T": grey when idle, blue dots while working, solid green when done. On a pinned tile it stays a grey dot "T" while working, since the corner dot already shows the work.
- **Notifications.** Pop-up notifications use a status dot instead of the type icon: green for success, red for an error, blue for info, a fading blue dot while loading, and an amber dot with a pulsing ring for a warning. The card is quieter, the close button shows only on hover, and new ones fade and drop in instead of sliding in from the right. They sit at the top of the window, left of the panel buttons. Thread notifications ("Thread completed", "Approval needed"…) show just the thread's name on one line next to the status dot, with a small arrow button to open the thread. Each notification is only as wide as its content. A notification that times out stays about 3 seconds longer before fading; closing it yourself is instant.
- **Smaller fixes:**
  - A row shows only the current provider's icon, not the providers it handed off from.
  - A provider icon takes its account's color instead of showing the initials badge. Accounts without a color keep the badge.
  - The Snooze, Settle and Wake buttons have a visible surface and no tooltips.
  - Usage rows are tinted instead of showing a bar.
  - The composer's stop button uses the text color instead of red.
  - The usage tooltip's reset line is shorter.
  - "MCP server needs a sign-in" notices are hidden from chats. Sign in from `/mcp` or claude.ai instead.

Dark and light mode both use the stock T3 Code colors.

## Animations

These are the exact SVGs the theme uses, colored for preview.

| Working | Waiting | No project: idle | No project: done |
| :---: | :---: | :---: | :---: |
| <img src="media/working.svg" alt="Blue dot field" height="60"> | <img src="media/waiting.svg" alt="Orbiting 3x3 ring" height="60"> | <img src="media/no-project-idle.svg" alt="Grey dot T" height="60"> | <img src="media/no-project-done.svg" alt="Green dot T" height="60"> |

## Install

1. Download [`t3-arcnet.json`](https://raw.githubusercontent.com/baseddesigner/t3code/main/t3-arcnet.json).
2. In T3 Code, open **Settings → Appearance**, choose **Create theme**, and import the file.
3. Pick **T3 Arcnet**.

To publish it from a T3 Code server to every client connected to it, save the file as `~/.t3/userdata/themes/t3-arcnet.json` on the server and run `t3 theme set t3-arcnet`.

## Notes

- Tested on T3 Code Nightly `0.1.14-nightly.20261201.5564`.
- T3 Code doesn't offer stable hooks for the sidebar details this theme changes, so it relies on the app's internal attributes. An update can break a piece of it. If something looks off, open an issue.
- Unofficial. Not affiliated with T3 Code or Ping Labs.

## License

MIT
