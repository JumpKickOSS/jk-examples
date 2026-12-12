# Vite beside the JVM (`[java.node] dir`)

A JVM API and a single-page frontend have two live loops in development: the JVM restarting on a
source change, and Vite serving the page with hot module reload and `/api` proxied to the JVM. This
sample builds both with no wrapper script and no `npm` step of your own: the front end is a node
build beside the JVM sources, so jk provisions Node.js, installs it and builds it. The Java-only jk
also ran its dev server under `jk dev`; JumpKick 0.72 does not yet (below).

```text
vite-sidecar/
  jk.toml                         # [java.application] main + [java.node] dir = "web"
  jk-lock.toml                    # committed; pins the dependencies and the Node.js release
  src/main/java/demo/Api.java     # JSON on /api/hello, port 8080
  src/test/java/demo/ApiTest.java # the API answers
  web/
    package.json                  # vite; `build` and `dev` scripts
    package-lock.json             # committed, like jk-lock.toml
    vite.config.js                # port 5173, /api → http://localhost:8080
    index.html, main.js           # fetches /api/hello on the same origin
```

The manifest:

```toml
name    = "vite-sidecar"
version = "0.0.1"

[java]
group   = "com.example"
version = 25

[java.application]
main = "demo.Api"

[java.node]
version = 24
dir     = "web"

[dev]
ready = "http://localhost:8080/api/hello"

[java.test-dependencies]
junit-jupiter = "…"
```

`[java.node] dir = "web"` makes `web/` a node build of this module ([Node.js](https://github.com/JumpKickOSS/jk/blob/main/docs/user/dev.md)):
`jk build` runs `npm ci` from the committed lock and `vite build`, and the bundle rides in the jar
under `static/`. `[dev] ready` is the JVM's own probe: the `ready ·` line (and `dev-ready` under
`-O jsonl`) waits until `/api/hello` answers, after the first start and after every restart, so a
fetch on `dev-ready` never races the JVM.

## Run it

The Java-only jk ran `web/`'s `dev` script under `jk dev` beside the JVM as the dev server
`vite-sidecar-node`, probed Vite's port (5173) and made it the front door, with `/api` proxied to
the JVM: the sidecar a hand-written `[dev.sidecars]` entry would have spelled out. Edit `Api.java`
and the JVM restarted while Vite kept its module graph; edit `web/main.js` and Vite hot-reloaded the
page.

JumpKick 0.72 does not infer a front end's dev server yet. `jk dev` builds the module (Node.js 24
downloaded if no install on the machine matches the lock, `web/` installed and bundled), starts the
JVM, says that it serves `web/` from the build, and makes 8080 the front door once `[dev] ready`
answers:

```console
$ curl -s http://localhost:8080/api/hello
{"message": "hello from the JVM"}
```

An edit to `Api.java` or to `web/main.js` rebuilds and restarts the JVM. Ctrl-C stops it. For
Vite's hot reload meanwhile, declare its dev script under `[dev.sidecars]`
([dev.md](https://github.com/JumpKickOSS/jk/blob/main/docs/user/dev.md)); `jk dev -O jsonl` turns
every line into an event with its source (`sidecar-output`, `app-output`).

## Build and test

```console
$ jk build -u
jk: + Build > Build successful. Built project - took 12.0s

$ jk test -u
jk: + Test > Tests passed - took 1.0s
```

The nightly runs this sample the way this page does — `jk dev`, a fetch of `/api/hello` through
the front door, Ctrl-C — and fails if anything outlives the session or a committed lock moved.

## Related

[jk dev](https://github.com/JumpKickOSS/jk/blob/main/docs/user/dev.md) ·
[jk.toml](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/manifest.md)

The `[java.nullness]` table adds `include = ["demo"]`: the sources live in `demo`, outside the group, which is the default package set NullAway checks.
