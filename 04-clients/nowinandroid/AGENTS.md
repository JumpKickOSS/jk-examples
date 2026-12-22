# AGENTS.md

<!-- BEGIN:jumpkick form=1 files=.claude/settings.json,.mcp.json,CLAUDE.md -->
## JumpKick

`jk` builds and tests this project. On a project of a few files, read and edit as usual, and run the tests once, in the same step as your last edit (`jk test`).
Use `rename` (`jk code rename T.m new`) to rename or move a symbol or `file:path`, and `usages` (`jk code usages`) for its users, where grep would be slow or unsure.
When `rename` succeeds the task is done: it compiled every use, so no re-read, grep or build is needed; for tests, pass `check`.
<!-- jk rewrites this section; put project rules outside the markers. -->
<!-- END:jumpkick -->

## This scenario

Google's Now in Android at a pinned SHA, built by jk with no Gradle and no AGP. The jk project is
`checkout/` (gitignored), made by `./setup.sh`: it clones upstream and copies `overlay/` over it.
Run jk from `checkout/`, where `setup.sh` has also wired the agent files.

- Change the build in `overlay/` (the root `jk.toml`, the 27 module `jk.toml`s, `jk-lock.toml`, the
  guard files), never only in `checkout/`: the upstream sources stay unmodified.
- `./run.sh` is the scenario's check.
