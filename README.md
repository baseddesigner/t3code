# T3 Code Arc

A theme for [T3 Code](https://github.com/pingdotgg/t3code). It keeps the stock colors and reworks the sidebar: pinned threads become a grid of small tiles, and a thread's state is a dot instead of a word.

One JSON file, no fork. Built only on T3 Code's theme system.

<img src="media/sidebar.png" alt="Sidebar with a grid of pinned tiles above three finished threads. Text is pixelated." width="334">

## Pinned threads

- **Tiles.** Pinned threads sit in a three-column grid. Each tile shows its project icon, the thread title as a tiny tag along the bottom, and the current provider (Claude, Codex, Antigravity…) as a small grey icon in the bottom-right corner. On hover, the icon uses its account's color. With one or two pins, the tiles widen to fill the row.
- **Status dot.** The top-right corner of a tile shows what its thread is doing:

  | Dot | Means |
  | --- | --- |
  | Blue, fading in and out | Working |
  | Green | Done |
  | Amber with a pulsing ring | Waiting for your approval |
  | Indigo with a pulsing ring | Waiting for your answer to a question |
  | Grey, fading in and out | Waiting on another thread or background work |
  | Grey, pulsing | Terminal process running |

- **Order.** Tiles follow T3 Code's own pin order, so a new pin goes first. While you drag a thread, the tiles unfold into compact rows so you can see where it will land, then fold back into the grid.

## Thread rows

- A blue dot field replaces the spinner and the "Working" label. An orbiting 3×3 ring replaces "Waiting"; the timer stays.
- The provider icon uses its account's color instead of showing the initials badge. Accounts without a color keep the badge. Only the current provider's icon is shown, not earlier providers the thread handed off from.
- Threads with no project get a dot "T" as their icon: grey when idle, the blue dot field while working, green when done.

## Thread groups

With T3 Code's **Thread groups** turned on in Labs, a group's heading is a small grey label, like the pinned header, and its threads are plain rows under it. A pinned thread in a group shows as a row under its group, not as a tile. T3 Code puts pinned groups right below the tiles.

A grouped row keeps only the current provider's icon on the right, like a thread card. A green dot at the top-left of the title means done, and a grey dot fading in and out means waiting. While working, a short blue dot field sits left of the provider icon.

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/groups-dark.svg"><img src="media/states/groups-light.svg" width="300" alt="Three pinned tiles, then a group heading with a count of 3 and three thread rows under it: the open one, grey, with a green done dot by its title; one with a short blue dot field by its provider icon; one with a grey fading dot by its title. Text is pixelated."></picture>

## Agent tasks

An agent's task list looks the same in the chat and in Thread details: a list in an outlined box, with a filled circle and check for done, a ring with an arc for in progress, and a dashed circle for waiting. In Thread details the arc spins and the task in progress is brighter. The chat prints its list as plain text, so there the marks come from a tiny font built into the theme (`tools/task-dots-font.py`): the arc stays still and the mark colors don't follow light and dark mode.

Thread details shows the list once **Agent tasks** is on in Settings → Appearance → Thread details. Claude threads only keep a task list when Claude Code runs with `CLAUDE_CODE_ENABLE_TODO_TOOLS=1`, for example in the `env` block of its `settings.json`.

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/tasks-dark.svg"><img src="media/states/tasks-light.svg" width="300" alt="An outlined box with three tasks: a filled circle with a check, a ring with a spinning arc, and a dashed circle. Text is pixelated."></picture>

## Notifications

- Notifications sit at the top of the window, left of the panel buttons, and are only as wide as their content.
- A status dot replaces the type icon: green for success, red for an error, blue for info or loading, and amber with a pulsing ring for a warning.
- Thread notifications ("Thread completed", "Approval needed"…) show only the thread's name, with a small arrow button to open it.
- New notifications fade and drop in. Notifications that time out stay about 3 seconds longer before fading out; closing one yourself is instant. The close button appears only on hover.

## Smaller fixes

- The Snooze, Settle and Wake buttons have a visible surface and no tooltips.
- Usage rows are tinted instead of showing a bar, and the usage tooltip's reset line is shorter.
- The composer's stop button uses the text color instead of red.
- "MCP server needs a sign-in" notices are hidden in chats. Sign in from `/mcp` or claude.ai instead.

Both light and dark mode use T3 Code's stock colors.

## Animations

Each state as it looks in the sidebar, with the theme's own animations. Text is pixelated.

<table>
<tr>
<td align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="media/states/working-dark.svg"><img src="media/states/working-light.svg" width="300" alt="Thread row with the blue dot field and a timer where the Working label was"></picture><br><sub>Working</sub></td>
<td align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="media/states/waiting-dark.svg"><img src="media/states/waiting-light.svg" width="300" alt="Thread row with the orbiting grey ring and a timer where the Waiting label was"></picture><br><sub>Waiting</sub></td>
</tr>
<tr>
<td align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="media/states/no-project-working-dark.svg"><img src="media/states/no-project-working-light.svg" width="300" alt="No-project thread row: the dot T icon and the status both show the blue dot field"></picture><br><sub>No project, working</sub></td>
<td align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="media/states/no-project-done-dark.svg"><img src="media/states/no-project-done-light.svg" width="300" alt="No-project thread row with a green dot T and the Done label"></picture><br><sub>No project, done</sub></td>
</tr>
<tr>
<td align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="media/states/no-project-idle-dark.svg"><img src="media/states/no-project-idle-light.svg" width="300" alt="No-project thread row with a grey dot T"></picture><br><sub>No project, idle</sub></td>
<td align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="media/states/tiles-dark.svg"><img src="media/states/tiles-light.svg" width="300" alt="Three pinned tiles with a blue fading dot, an amber pulsing ring and a green dot"></picture><br><sub>Pinned tiles: working, approval, done</sub></td>
</tr>
</table>

## Install

1. Download [`t3-arcnet.json`](https://raw.githubusercontent.com/baseddesigner/t3code/main/t3-arcnet.json).
2. In T3 Code, open **Settings → Appearance**, choose **Create theme**, and import the file.
3. Pick **T3 Code Arc**.

To publish it from a T3 Code server to every connected client, save the file as `~/.t3/userdata/themes/t3-arcnet.json` on the server and run `t3 theme set t3-arcnet`.

## Notes

- Tested on T3 Code Nightly `0.1.16-nightly.20261208.5941`.
- T3 Code has no stable hooks for most of what this theme changes, so the theme relies on the app's internal markup. An update can break part of it. If something looks off, open an issue.
- Unofficial. Not affiliated with T3 Code or Ping Labs.

## License

MIT
