# macclip — Design

## Problem

Typing is slow for quick thoughts. Superwhisper on Mac produces excellent transcriptions, but the text lands on Mac. The primary working machine is Romeo (Ubuntu/Wayland). There's no native cross-machine clipboard sync that handles Wayland and respects the LAN-only constraint.

## Solution

A minimal push-based bridge:

1. Mac watcher detects clipboard change
2. POSTs new text to Romeo listener over LAN HTTP
3. Romeo writes it to Wayland clipboard via `wl-copy`
4. User presses `Ctrl-V` in whatever app is focused

## Architecture decisions

### Why polling instead of a native clipboard event hook?

macOS does not expose a clipboard change event in a way that's trivially scriptable from bash. `NSPasteboard`'s `changeCount` requires an Objective-C or Swift wrapper. Polling `pbpaste` every 0.5s is good enough for human typing/dictation cadence and keeps the watcher as a plain bash script with no build step.

### Why HTTP instead of SSH tunneling or a named pipe?

- SSH tunnel adds session management complexity
- Named pipe requires both machines to share a filesystem (NFS, etc.)
- HTTP over LAN is stateless, restartable, and testable with `curl`
- Bearer token is sufficient for LAN trust boundary

### Why Flask instead of a compiled server?

Single-file, no build step. Romeo is a dev machine; startup time and resource use are not constraints.

### Why SQLite for history?

- Zero-dependency on Romeo
- Queryable with standard tools
- Enough for hundreds of thousands of clips
- Schema is simple: `id, ts, source, text`

### Why port 8765?

Not commonly used, above the privileged range, easy to remember.

## Security model

- Token is a shared secret in `$CLIP_TOKEN` on both machines
- HTTP (not HTTPS) — acceptable for LAN-only use; add TLS if routing over internet
- Listener binds to `0.0.0.0` — firewalled at the OS level to LAN only

## Component boundaries

```
┌─────────────────────────────────┐
│ Mac                             │
│  Superwhisper → clipboard       │
│  macclip-watch.sh               │
│    pbpaste (poll 0.5s)          │
│    curl POST /clip              │
└────────────────┬────────────────┘
                 │ HTTP LAN
┌────────────────▼────────────────┐
│ Romeo (Ubuntu/Wayland)          │
│  macclip-listener.py            │
│    Flask /clip endpoint         │
│    token validation             │
│    SQLite write                 │
│    wl-copy                      │
└─────────────────────────────────┘
```
