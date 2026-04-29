# macclip — Future Plans

## Phase 1: Solid foundation (current)

- [x] Mac watcher → Romeo listener over LAN HTTP
- [x] SQLite clip history on Romeo
- [x] Bearer token auth
- [ ] End-to-end test with Superwhisper
- [ ] Deployed on romeo as a running service
- [ ] Deduplication (prevent spam on watcher restart)

## Phase 2: Reliability & convenience

- [ ] Systemd unit for Romeo listener (auto-start on boot)
- [ ] LaunchAgent plist for Mac watcher (auto-start on login)
- [ ] `macclip history` CLI — show recent clips from SQLite
- [ ] `macclip last` — re-push the most recent clip
- [ ] `macclip pick` — interactive fzf selector over clip history
- [ ] Unix socket option for localhost-only use (skip HTTP overhead)

## Phase 3: Voice intent routing

The big leap: from **dictation → paste** to **voice → action**.

Clip text is inspected for command prefixes before being routed:

| Prefix | Action |
|--------|--------|
| `create issue: …` | Creates a GitHub issue in a configured repo |
| `note: …` | Appends to local notes DB or Notion |
| `todo: …` | Adds to task list |
| `search archive: …` | Triggers video archive search |
| `slack: …` | Drafts a Slack message |

Unrecognized text falls through to normal clipboard paste behavior.

### Implementation sketch

```
macclip-listener.py receives clip
  ↓
route(text):
  if text.startswith("create issue:") → github_issue(text)
  elif text.startswith("note:") → append_note(text)
  elif text.startswith("todo:") → add_todo(text)
  else → wl-copy (current behavior)
```

This turns macclip into a **voice command dispatcher** with zero new hardware.

## Phase 4: Feedback loop

- [ ] Small status indicator on Mac (menubar or HUD):
  - 🔴 listening (pedal held)
  - 🟡 transcribing
  - 🟢 sent / action taken
- [ ] Confirmation feedback from Romeo: toast notification or terminal bell
- [ ] Error surfacing: auth failure, Romeo unreachable, route failed

## Phase 5: MCP integration

Once the routing layer exists, macclip can become an MCP tool:

```
voice → macclip → MCP → Claude Code agent
```

Triggering Claude Code actions by voice:
- "run the tests"
- "commit this"
- "explain what I just wrote"

## Big picture

macclip is the **input layer** for a broader knowledge system:

```
capture  → store     → search      → act
(voice)    (SQLite,    (video        (Slack,
            Notion,     archive,      GitHub,
            GitHub)     notes DB)     terminal)
```

This completes the loop: ideas are captured as fast as you can speak them, routed to the right system, and immediately searchable.
