# 📋 macclip — Mac-to-Romeo Clipboard Sync

Cross-machine clipboard sync: captures text from Mac clipboard (via Superwhisper or manual copy) and pushes it to Romeo (Ubuntu/Wayland) in real time.

## Use Case

Foot pedal → dictate on Mac → Superwhisper transcribes → clipboard updated → Romeo receives it → `Ctrl-V` into current Ubuntu app.

Eventually: **voice → intent → action** — speak a command prefix and route it directly to GitHub, notes, Slack, or the terminal.

## Architecture

```
Mac Superwhisper
  ↓
macOS clipboard
  ↓ watcher (polls pbpaste every 0.5s)
HTTP/LAN with shared bearer token
  ↓
romeo listener (Flask, port 8765)
  ↓
SQLite history (~/.local/share/macclip/history.sqlite3)
  ↓
wl-copy
  ↓
Ctrl-V into current Ubuntu app
```

## Components

### Mac watcher (`macclip-watch.sh`)
- Polls `pbpaste` every 0.5s
- On change, POSTs JSON to `http://romeo.local:8765/clip`
- Auth via Bearer token (`$CLIP_TOKEN`)

### Romeo listener (`macclip-listener.py`)
- Flask server on port 8765
- Receives clip, validates token
- Writes to SQLite history
- Calls `wl-copy` to set Wayland clipboard

## Setup

**Romeo (Ubuntu):**
```bash
sudo apt install wl-clipboard python3-flask
export CLIP_TOKEN='some-long-random-string'
python3 macclip-listener.py
```

**Mac:**
```bash
brew install jq
export CLIP_TOKEN='same-long-random-string'
./macclip-watch.sh
```

## Planned Enhancements

- [ ] Deduplication on Romeo side
- [ ] `macclip history` — show recent clips
- [ ] `macclip last` — re-push most recent clip
- [ ] `macclip pick` — interactive selector (fzf)
- [ ] Systemd unit for Romeo listener (auto-start)
- [ ] LaunchAgent plist for Mac watcher (auto-start)
- [ ] Voice command prefix routing (`"create issue: …"`, `"note: …"`, `"todo: …"`)
- [ ] Status indicator (listening / transcribing / sent)
- [ ] Unix socket option for localhost-only use

## Vision

This is the **input layer** for a broader voice-driven workflow system:

```
capture (voice + foot pedal)
  → store (notes, GitHub issues, book annotations)
    → search (video archive, notes DB)
      → act (Slack, terminal, browser)
```

> Press pedal → speak → release → text (or action) appears on main machine
