# Line-count build logic

Project build logic: the `.jk/scripts/` convention directory next to `jk.toml`, holding **stem
scripts** that run at named anchors of the build. Reference doc:
[jk.toml for JumpKick Java](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/manifest.md).

`.jk/scripts/after-resources.groovy` runs after resources are copied. It counts lines of Java under
`src/`, writes the total to `line-count.txt` in its `outDir`, and jk merges that directory
into the module's resources — so `demo.App` reads `/line-count.txt` back off the classpath
at runtime. No script, no resource: the sample only prints a number if its own build logic
ran.

```text
line-count/
  jk.toml
  jk-lock.toml               # committed; every version pinned
  .jk/
    after-resources.groovy   # the only stem script here
  src/main/java/demo/App.java
  src/test/java/demo/AppTest.java
```

The script writes only to `outDir`
(`target/generated-sources/jk-logic-out-after-resources/`), which jk creates empty before
each run — it is the only place a stem script may write, and the only thing the action cache
captures.

## Run it

```bash
cd 05-recipes/build-logic/line-count
jk lock     # already committed; re-run only after editing jk.toml
jk build
jk run
jk test
```

```text
$ jk build
info: Java:test Jdk: tests run on temurin-25.0.4.1: line-count
jk: + Build > Build successful. Built project - took 1.3s

$ jk run
jk: > Run > Build successful. Built project - took 39ms
Line Count: 79

$ jk test
info: Java:test Jdk: tests run on temurin-25.0.4.1: line-count
jk: + Test > Tests passed. Build up to date (served from cache) - took 22ms
```

`79` is this sample's own Java, `src/main` and `src/test` together, so the number moves when
you edit either. Nothing asserts a literal count — see below.

## What the test proves

`AppTest` counts the same tree again, in Java, and compares that with what `App` reads off
the classpath. So it fails when the script did not run (no resource at all), when the
resource is stale or wrong (numbers differ), and when the walk finds nothing to count (guard
before the comparison). It cannot pass by agreeing with itself, and it needs no update when
the sources grow.

## Caching

Stem scripts are action-cached on the module's sources, `jk.toml` and `jk-lock.toml`, so an
unchanged tree replays the previous output instead of re-running the script:

```text
$ jk build
jk: + Build > Build successful. Build up to date - took 19ms
```

Test sources are part of that key, which is why editing `AppTest` re-runs the count rather
than leaving a stale number behind. `jk build -F` forces a re-run.

## Failure modes

**Build logic disabled.** Add `logic = "off"` under a `[java.build]` table in `jk.toml` and the
script stops running — the resource is gone, and the sample says so instead of printing a
wrong number:

```text
$ jk run
Exception in thread "main" java.lang.IllegalStateException: /line-count.txt is not on the classpath: build logic under .jk/ did not run
	at demo.App.lineCount(App.java:20)
	at demo.App.main(App.java:13)
```

`jk test` fails on the same message, which is the point of the test.

**A script left at the top of `.jk/`.** Only `.jk/scripts/` is build logic. A script left
directly in `.jk/` does not run, and the build says so once instead of skipping it quietly.

## Variations

- `[java.build] logic = "tools/codegen"` points the convention elsewhere; `logic = "off"` disables
  it. Omit the table to use `.jk/scripts/`, as this sample does.
- Other anchors (`before-compile`, `after-compile`, `before-package`), `.kts` scripts, and
  the workspace-root stems (`after-build`, `guard`) work the same way; this sample stays at
  one anchor on purpose. See [jk.toml for JumpKick Java](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/manifest.md).
