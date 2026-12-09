# T3 Code Arc

A sidebar theme for [T3 Code](https://github.com/pingdotgg/t3code), plus the settings we changed from the defaults to run many agent threads at once.

- **[Setup tips](#setup-tips)** work with any theme.
- **[What the theme changes](#what-the-theme-changes)** is the look: one JSON file, stock colors, no fork.

<img src="media/sidebar.png" alt="Sidebar with a grid of pinned tiles above three finished threads. Text is pixelated." width="334">

## Install

1. Download [`t3-arcnet.json`](https://raw.githubusercontent.com/baseddesigner/t3code/main/t3-arcnet.json).
2. Open **Settings → Appearance**, choose **Create theme**, and import the file.
3. Pick **T3 Code Arc**.

On a server that several devices connect to, save the file as `~/.t3/userdata/themes/t3-arcnet.json` and run `t3 theme set t3-arcnet`.

## Setup tips

Everything here is off by default. Server settings are per machine, so repeat them on each server you run threads on.

### 1. Pin the threads you keep coming back to

Pinned threads stay at the top of the sidebar. With the theme they become small tiles, so twenty take the space of four rows.

### 2. Group related threads

**Settings → Labs → Thread groups.** Then right-click a thread and choose **Group**, or ask an agent to group threads for you.

### 3. Show the agent's task list

1. Open Thread details with <kbd>⌘</kbd><kbd>⇧</kbd><kbd>B</kbd>.
2. **Settings → Appearance → Thread details**: tick **Agent tasks**. Usage limits and Context window are in the same menu.
3. Claude only keeps a task list with this in Claude Code's `settings.json`, once per account. Codex needs nothing.

   ```json
   { "env": { "CLAUDE_CODE_ENABLE_TODO_TOOLS": "1" } }
   ```

### 4. Compact idle threads before you return

**Settings → Providers → Compact idle threads**: choose before the cache expires. Otherwise a long Claude thread compacts after you send a message, and you wait.

It compacts every idle thread over 200,000 tokens, including ones you never reopen. Each compaction is cheaper than one on return.

### 5. Keep working through usage limits

- **Settings → Threads → Resume after usage limits**: threads continue on their own when the limit resets.
- **Settings → Threads → Fallback model**: new threads use it when the default model's provider is out of usage.
- **Settings → Providers**: add a second account of the same provider. Give each account a color, and the theme shows it on the provider icon.

### 6. Tell agents to leave pinned threads alone

An agent that settles its own thread also removes its pin. Add this to `AGENTS.md` or `CLAUDE.md`:

```
A scheduled or automated run with nothing for the owner settles its own thread,
unless the thread is pinned. A pin is the owner's, and settling removes it.
```

### 7. Other switches we keep on

| Setting | What it does |
| --- | --- |
| General → In-app notifications | Shows a notice inside the app when a thread finishes or needs you |
| Labs → Linked environments | Lets agents on one machine work on another |
| Labs → MCP gateway | T3 Code signs in to HTTP MCP servers once, for all agents |
| Labs → Suggest next prompt | Predicts your next message; <kbd>Tab</kbd> accepts it. Each one is an extra request on your plan |
| Devices → Agents can use devices | Agents can drive iOS and Android simulators |

## What the theme changes

### Pinned tiles

A three-column grid. Each tile has the project icon, the title as a small tag, the provider icon, and a status dot:

| Dot | Means |
| --- | --- |
| Blue, fading | Working |
| Green | Done |
| Amber, pulsing ring | Waiting for your approval |
| Indigo, pulsing ring | Waiting for your answer |
| Grey, fading | Waiting on another thread or background work |
| Grey, pulsing | Terminal process running |

### Thread rows

- A blue dot field replaces the spinner and "Working". An orbiting ring replaces "Waiting".
- The provider icon uses its account's color, and only the current provider is shown.
- Threads with no project get a dot "T" icon.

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

### Groups

Group headings are small grey labels. A grouped row shows a green dot by its title when done, a grey fading dot when waiting, and a short blue dot field while working.

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/groups-dark.svg"><img src="media/states/groups-light.svg" width="300" alt="Three pinned tiles, then a group heading with a count of 3 and three thread rows under it: the open one, grey, with a green done dot by its title; one with a short blue dot field by its provider icon; one with a grey fading dot by its title. Text is pixelated."></picture>

### Task list

An outlined box in both Thread details and the chat: a filled check for done, a ring with an arc for in progress, a dashed circle for waiting.

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/tasks-dark.svg"><img src="media/states/tasks-light.svg" width="300" alt="An outlined box with three tasks: a filled circle with a check, a ring with a spinning arc, and a dashed circle. Text is pixelated."></picture>

### Notifications

- They sit at the top of the window and are only as wide as their content.
- A status dot replaces the type icon.
- Thread notifications show only the thread's name, with an arrow to open it.

### Smaller fixes

- Snooze, Settle and Wake buttons have a visible surface.
- Usage rows are tinted instead of showing a bar.
- The stop button uses the text color instead of red.
- "MCP server needs a sign-in" notices are hidden in chats.

## Notes

- Tested on T3 Code Nightly `0.1.16-nightly.20261208.5941`.
- The theme relies on the app's internal markup, so an update can break part of it. Open an issue if something looks off.
- Unofficial. Not affiliated with T3 Code or Ping Labs.
- Text in the images is pixelated.

## License

MIT
