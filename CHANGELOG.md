# Changelog

## [Unreleased]

### Added
- Initial Mac watcher script (`macclip-watch.sh`) — polls `pbpaste` every 0.5s, POSTs to Romeo listener
- Initial Romeo listener (`macclip-listener.py`) — Flask server, SQLite history, `wl-copy` integration
- Bearer token authentication between watcher and listener
- README with architecture diagram and setup instructions
- CLAUDE.md with dev context
- Design doc (`docs/design.md`)
- Future plans doc (`docs/future-plans.md`)
