# macclip — Claude Code Context

## What this is

macclip is a two-machine clipboard bridge: a Mac watcher captures clipboard changes and POSTs them to a Flask listener on Romeo (Ubuntu/Wayland), which writes them to SQLite and calls `wl-copy` to set the Wayland clipboard. The immediate driver is Superwhisper + foot pedal push-to-talk: speak on Mac, text lands on Romeo ready to paste.

## Repo layout

```
macclip-watch.sh        Mac side: polls pbpaste, POSTs to Romeo
macclip-listener.py     Romeo side: Flask server, SQLite, wl-copy
docs/
  design.md             Architecture decisions and component breakdown
  future-plans.md       Roadmap: voice intent routing, status UI, etc.
CHANGELOG.md            Version history
```

## Dev conventions

- Mac watcher is a plain bash script (no deps beyond `jq` and `curl`)
- Romeo listener is a single-file Python/Flask script
- Auth is a shared bearer token (`$CLIP_TOKEN` env var on both sides)
- SQLite DB lives at `~/.local/share/macclip/history.sqlite3` on Romeo
- Port 8765 on Romeo (`romeo.local` mDNS)

## Running locally

**Romeo:**
```bash
export CLIP_TOKEN='your-secret-token'
python3 macclip-listener.py
```

**Mac:**
```bash
export CLIP_TOKEN='your-secret-token'
chmod +x macclip-watch.sh
./macclip-watch.sh
```

## Testing

```bash
# from Mac, after starting both sides:
echo "hello from mac" | pbcopy
# romeo clipboard should now contain "hello from mac"
```

## Key constraints

- Romeo runs Wayland — must use `wl-copy`, not `xclip`/`xdotool`
- Mac watcher polls (no native clipboard change event API in bash); 0.5s is the current interval
- Token is plain env var — do not hardcode or commit it
