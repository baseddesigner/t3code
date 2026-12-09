# T3 Code Arc

A theme for [T3 Code](https://github.com/pingdotgg/t3code), and a guide to the setup around it: the settings, switches and habits that aren't obvious when you first try T3 Code with many agent threads at once.

The theme keeps the stock colors and reworks the sidebar. Pinned threads become a grid of small tiles, and a thread's state is a dot instead of a word. It is one JSON file, with no fork, built only on T3 Code's theme system.

<img src="media/sidebar.png" alt="Sidebar with a grid of pinned tiles above three finished threads. Text is pixelated." width="334">

## Start here

Six things to do first. Each has its own section below.

1. **[Install the theme](#install).** One file, imported in Settings → Appearance.
2. **[Pin the threads you keep coming back to](#pin-your-long-running-threads).** They become tiles with a status dot.
3. **[Turn on Thread groups](#group-related-threads).** It is a Labs feature and off by default.
4. **[Turn on the agent's task list](#see-what-the-agent-is-working-on).** It needs one setting in T3 Code and, for Claude, one in Claude Code.
5. **[Tell your agents to leave pinned threads alone](#keep-agents-from-unpinning-your-threads).** Settling a thread removes its pin.
6. **[Compact idle threads before you come back](#compact-idle-threads-before-you-come-back).** The setting is per machine, so set it on every server you use.

## Pin your long-running threads

Pinned threads sit in a three-column grid at the top of the sidebar, so twenty of them take the space of four normal rows.

- **Tiles.** Each tile shows its project icon, the thread title as a tiny tag along the bottom, and the current provider (Claude, Codex, Antigravity…) as a small grey icon in the bottom-right corner. On hover, the icon uses its account's color. With one or two pins, the tiles widen to fill the row.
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

## Read a thread's state at a glance

The rows under the tiles use the same dots, so you can scan the sidebar without reading labels.

- A blue dot field replaces the spinner and the "Working" label. An orbiting 3×3 ring replaces "Waiting"; the timer stays.
- The provider icon uses its account's color instead of showing the initials badge. Accounts without a color keep the badge. This matters once you run more than one account of the same provider: the color tells you which account a thread is spending from.
- Only the current provider's icon is shown, not earlier providers the thread handed off from.
- Threads with no project get a dot "T" as their icon: grey when idle, the blue dot field while working, green when done.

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

Each card shows the theme's own animation. Text is pixelated.

## Group related threads

T3 Code can put threads under a shared heading, for example a lead thread with the threads it works with. The feature is called **Thread groups** and it is off by default.

- **Turn it on:** Settings → Labs → Thread groups, on each machine.
- **Make a group:** right-click a thread in the sidebar and choose **Group**, or ask an agent to group threads for you. Agents have a tool for it.

With the theme, a group's heading is a small grey label, like the pinned header, and its threads are plain rows under it. A pinned thread in a group shows as a row under its group, not as a tile. T3 Code puts pinned groups right below the tiles.

A grouped row keeps only the current provider's icon on the right. A green dot at the top-left of the title means done, and a grey dot fading in and out means waiting. While working, a short blue dot field sits left of the provider icon.

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/groups-dark.svg"><img src="media/states/groups-light.svg" width="300" alt="Three pinned tiles, then a group heading with a count of 3 and three thread rows under it: the open one, grey, with a green done dot by its title; one with a short blue dot field by its provider icon; one with a grey fading dot by its title. Text is pixelated."></picture>

## See what the agent is working on

Agents can keep a task list while they work, and T3 Code can show it in two places: inside the chat, and in the Thread details panel. Neither is fully on by default.

1. **Open Thread details.** Press <kbd>⌘</kbd><kbd>⇧</kbd><kbd>B</kbd> in a thread, or use the first button at the top right of the thread.
2. **Add the task list to it.** Settings → Appearance → Thread details, then tick **Agent tasks**. The same menu has Usage limits and Context window, which are also off by default.
3. **Give Claude its task tools.** When T3 Code runs Claude Code, Claude gets no task tools unless `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` is set, so there is no list to show. Put it in the `env` block of Claude Code's `settings.json`, once per Claude account:

   ```json
   { "env": { "CLAUDE_CODE_ENABLE_TODO_TOOLS": "1" } }
   ```

   Codex needs nothing; its plan steps fill the same list.

Agents decide for themselves when a task list is worth keeping, usually on work with three or more steps, so short threads show none.

With the theme, the list looks the same in both places: an outlined box, with a filled circle and check for done, a ring with an arc for in progress, and a dashed circle for waiting. In Thread details the arc spins and the task in progress is brighter. The chat prints its list as plain text, so there the marks come from a tiny font built into the theme (`tools/task-dots-font.py`): the arc stays still and the mark colors don't follow light and dark mode.

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/tasks-dark.svg"><img src="media/states/tasks-light.svg" width="300" alt="An outlined box with three tasks: a filled circle with a check, a ring with a spinning arc, and a dashed circle. Text is pixelated."></picture>

## Keep agents from unpinning your threads

A scheduled or automated thread can settle itself when it has nothing for you, which keeps the sidebar clean. But settling a thread also removes its pin, so a pinned thread that runs on a schedule quietly drops out of your tiles.

T3 Code's own auto-settle already skips pinned threads. An agent that settles its own thread does not. Add a rule to the instructions your agents read (`AGENTS.md`, `CLAUDE.md`):

```
A scheduled or automated run with nothing for the owner settles its own thread,
unless the thread is pinned. A pin is the owner's, and settling removes it.
```

Agents can check this themselves: reading a thread through T3 Code's tools shows whether it is pinned.

## Compact idle threads before you come back

A long Claude thread has to be compacted at some point. By default that can happen when you return to it, so you type a message and then wait for the compaction before the agent starts.

T3 Code can do it while you are away instead. In Settings, set **Compact idle threads** to compact just before the prompt cache expires. It applies to idle Claude threads over 200,000 tokens, and the choices are after you return, just before the cache expires, or never.

- **It is set per machine.** A thread follows the setting of the server it runs on, not the one on your laptop. If you also run threads on a remote server, open Settings with that environment selected and set it there too. This is the usual reason a thread still compacts on return.
- **It trades usage for waiting.** Every idle thread over the threshold gets compacted, including ones you never reopen. Each compaction is cheaper than one on return, because the cache is still warm.
- **Providers can override it.** Each Claude provider has its own override, so check there if one account behaves differently.

## Quieter notifications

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

## Install

1. Download [`t3-arcnet.json`](https://raw.githubusercontent.com/baseddesigner/t3code/main/t3-arcnet.json).
2. In T3 Code, open **Settings → Appearance**, choose **Create theme**, and import the file.
3. Pick **T3 Code Arc**.

If you run a T3 Code server that several devices connect to, publish the theme once for all of them: save the file as `~/.t3/userdata/themes/t3-arcnet.json` on the server and run `t3 theme set t3-arcnet`.

## Notes

- Tested on T3 Code Nightly `0.1.16-nightly.20261208.5941`.
- T3 Code has no stable hooks for most of what this theme changes, so the theme relies on the app's internal markup. An update can break part of it. If something looks off, open an issue.
- Unofficial. Not affiliated with T3 Code or Ping Labs.

## License

MIT
