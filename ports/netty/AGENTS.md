# AGENTS.md

<!-- BEGIN:jumpkick -->
## JumpKick

**JumpKick** (`jk`) builds, tests and indexes this project: `jk` MCP tools first, the CLI as fallback.
JumpKick rewrites this section; put project rules outside the markers.

| To | MCP | CLI |
|---|---|---|
| test, fix what the verdict names, rerun | `build()` | `jk test -a` |
| some tests / one suite | `build(tests=[T])` / `build(suites=[s])` | `-S T` / `-s s` |
| build | `build(kind=build)` | `jk -a build` |
| every error of the last run | `diagnostics()` | `jk results -A` |
| who uses `T.m`, `T.f`, `T`, `env:NAME` / rename it | `usages` / `rename` | `jk code usages` |
| anything else | `skill(topic=…)` | `jk skill <topic>` |

- Done when `build()` is OK, or when `rename` says the task is done (it ran the tests).
  `· up to date`: nothing was left to run. A `W` saying an input moved: rerun.
- A complete `usages` answer is final: do not grep, re-read or re-test to check it.
<!-- END:jumpkick -->

## This scenario

Netty at a pinned tag, ported to jk. The jk project is `checkout/` (gitignored), made by
`./setup.sh`: it clones upstream and copies `overlay/` over it. Run jk from `checkout/`, where
`setup.sh` has also wired the agent files.

- Change the build in `overlay/` (the root `jk.toml`, each module's `jk.toml`, `jk-lock.toml`, the
  guard files), never only in `checkout/`: the next `./setup.sh` resets the checkout to the tag.
- `MODULE_MAP.md` maps Maven modules to jk modules; `PARITY.md` records where the port deviates.
- `./run.sh` is the scenario's check.
