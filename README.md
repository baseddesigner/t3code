# T3 Code Arc

A sidebar theme for [T3 Code](https://github.com/pingdotgg/t3code). One JSON file, stock colors, no fork.

[Install](#install) · [Setup tips](#setup-tips) · [How we run projects](#how-we-run-projects-on-it) · [What the theme changes](#what-the-theme-changes)

<img src="media/sidebar.png" alt="Sidebar with a grid of pinned tiles above three finished threads. Text is pixelated." width="334">

## Install

1. Download [`t3-arcnet.json`](https://raw.githubusercontent.com/baseddesigner/t3code/main/t3-arcnet.json).
2. Open **Settings → Appearance**, choose **Create theme**, and import the file.
3. Pick **T3 Code Arc**.

On a server that several devices connect to, save the file as `~/.t3/userdata/themes/t3-arcnet.json` and run `t3 theme set t3-arcnet`.

## Setup tips

These are our preferences. They work with any theme.

### 1. Pin the threads you keep coming back to

Settling a thread removes its pin. We add this rule to `AGENTS.md`.

```text
After an automated run, settle your thread only if it’s unpinned and needs no reply.
```

### 2. Group related threads

Enable **Settings → Labs → Thread groups**, then right-click a thread and choose **Group**. Turn on **Thread pop-out windows** in Labs to open two threads side by side.

### 3. See where the tokens go

Open **Settings → Appearance → Thread details**. On Mac, <kbd>⌘</kbd><kbd>⇧</kbd><kbd>B</kbd> toggles the panel.

- Enable **Context window** for input, cached input and output tokens when available.
- Enable **Usage limits** for the account’s remaining allowance.
- Hide **Agent tasks** if old checklists linger. You’ll still see tasks in chat.

### 4. Compact idle threads before you return

Choose the environment that runs the thread. We use two independent settings.

- **While idle** — Under **Providers → Advanced → Compact idle threads**, choose **Before the cache expires (beta)**. Claude can compact threads over 200,000 tokens even if you never reopen them. That counts toward usage.
- **While working** — Enable **Labs → Background compaction** on one server first. Codex requires remote compaction v2. Claude prepares a summary on a copy and can switch between turns.

Compare similar days before and after. Track compaction time, failures and uncached input separately.

### 5. Keep working through usage limits

Under **Settings → Threads**, enable **Resume after usage limits** and pick a **Fallback model** for new threads. Add a second account under **Providers** and give each account a distinct color.

### 6. Other settings we use

| In Settings | Our choice |
| --- | --- |
| Chat → Resize image attachments | Off for tall screenshots. Original dimensions up to 10 MB per image. |
| General → Thread notifications | Sound only. |
| General → Only when a thread needs you | On. No sound when a thread just finishes. |
| General → In-app notifications | On for finished threads and requests for input. |
| Threads → Suggest next prompt | Accept with <kbd>Tab</kbd>. Suggestions cost extra requests. |
| Threads → Snooze options | Add times that fit your day. |
| Labs → MCP gateway | Share T3-managed HTTP sign-ins across agents. |
| Devices → Agents can use devices | Let agents test on simulators and emulators. |

## How we run projects on it

### Give each thread one job

1. Keep a standing thread for each area, such as SEO or infrastructure. Give it one number to watch and a log in the repo. Group these threads under a pinned lead.
2. Route work to the thread that owns it. Delegate independent reviews in parallel. For cross-machine builds, link environments in Settings and give each agent a separate Git worktree.
3. Put shared rules in `AGENTS.md` and reference it with `@AGENTS.md` in `CLAUDE.md`. Commit only your own paths, leave other edits alone and run every check you can before handing back.
4. Enable MCP servers only in projects that use them.

### Check changes before they ship

1. For anything that moves, record the problem before changing code. After the fix, repeat the same steps and compare the two clips.
2. For a change in how something looks, take a before and after picture.
3. Have a model from another provider review bigger changes. Fix what it finds, then ask it to read the new version.
4. Say what you didn't check, such as Safari or a real phone.

We keep a rule like this in `AGENTS.md`.

```text
Before changing something that moves, record the problem. After the fix, repeat the same steps
and put both clips side by side. Show the clip in your reply and attach it to the pull request.
In public repos, record public pages only.
```

### Attach video to pull requests

Join the two clips, then attach the result. This needs [FFmpeg](https://ffmpeg.org), clips of the same height and [GitHub CLI](https://cli.github.com) 2.99 or newer.

```sh
ffmpeg -i before.mp4 -i after.mp4 -filter_complex hstack before-after.mp4
gh pr edit 123 --attach before-after.mp4
```

The video plays at the end of the description. Above it, we write what was wrong, what changes for people, the proof, the risk, how to undo it and what wasn't checked.

### Choose the model that will actually run

Check the destination in **Settings → Scheduled tasks**. Even a fresh session uses the destination thread’s current model. Give automation its own thread to keep manual replies on a different model.

We use Sonnet for routine reads and batch work, Haiku for simple lookups and Opus for difficult reviews. Set the child’s model explicitly so it doesn’t inherit Fable from a lead.

### Skip clean checks

Edit a scheduled task and fill in **Gate script**. Exit 0 starts the agent. A nonzero exit skips it.

Replace `./check` with your shell command and `OK` with its exact success message.

```sh
result=$(./check 2>&1) || exit 0
[ "$result" != "OK" ]
```

Only a successful match skips the run. Findings and command errors wake the agent. Keep the check under the 60-second timeout.

### Balance Claude accounts

Our private script runs every 15 minutes. You can use the same rules without installing the theme.

1. Check remaining usage. For routine moves, wait until the thread is idle and its prompt cache expires.
2. Below 30% weekly allowance remaining, look for an account with at least **40 percentage points** more. Below 10%, or when signed out, skip the cache wait.
3. Switch idle threads with `t3 thread configure`, preserving the model and options. A worker handles interruptions, fallback and continuation.
4. Verify the account and model with `t3 thread configure --json <thread-id>` before starting a three-hour cooldown. Recheck blocked moves in 15 minutes.
5. Rank recurring jobs by uncached input and review the biggest ones first.

## What the theme changes

### Pinned tiles

Pinned threads form a three-column grid above pinned groups. Each tile shows the project, title, provider and status.

| Dot | Means |
| --- | --- |
| Blue, fading | Working |
| Green | Done |
| Amber, pulsing ring | Waiting for your approval |
| Indigo, pulsing ring | Waiting for your answer or action |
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

Headings are small grey labels. A row shows a green dot when done, a grey fading dot when waiting, and a short blue dot field while working.

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/groups-dark.svg"><img src="media/states/groups-light.svg" width="300" alt="Three pinned tiles, then a group heading with a count of 3 and three thread rows under it: the open one, grey, with a green done dot by its title; one with a short blue dot field by its provider icon; one with a grey fading dot by its title. Text is pixelated."></picture>

### Task list

In chat and the optional **Agent tasks** panel, a check means done, a spinning arc means working and a dashed ring means pending.

<details>
<summary>Enable task tools in Claude Code</summary>

For each Claude account, merge this into its `settings.json`. Codex needs no extra setup.

```json
{ "env": { "CLAUDE_CODE_ENABLE_TODO_TOOLS": "1" } }
```

</details>

<picture><source media="(prefers-color-scheme: dark)" srcset="media/states/tasks-dark.svg"><img src="media/states/tasks-light.svg" width="300" alt="An outlined box with three tasks: a filled circle with a check, a ring with a spinning arc, and a dashed circle. Text is pixelated."></picture>

### Notifications

Small pills at the top of the window, with a status dot. Thread notifications show only the thread's name and an arrow to open it.

### Smaller fixes

- Snooze, Settle and Wake buttons have a visible surface.
- Usage bars have a pace marker. It dims when you’re under pace and stays bright when you’re on or over pace. Hover for percentages and reset times, or click to open Usage.
- The stop button uses the text color instead of red.
- "MCP server needs a sign-in" notices are dimmed in chats, and hidden when they offer no way to turn the server off.

## Notes

- Setup tips checked on [Nightly 6171](https://github.com/pingdotgg/t3code/releases/tag/v0.1.17-nightly.20261213.6171). Sidebar statuses and usage limits tested in light and dark Chromium fixtures using [Nightly 6235](https://github.com/pingdotgg/t3code/releases/tag/v0.1.17-nightly.20261214.6235) styles.
- The theme relies on the app's internal markup, so an update can break part of it.
- Unofficial. Not affiliated with T3 Code or Ping Labs.
- Text in the images is pixelated.

## License

MIT
