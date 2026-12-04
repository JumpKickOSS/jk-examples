# 05-recipes/lint/checkstyle — Checkstyle as a cached guard step

`[java.lint] checkstyle` names the rule set; the `lint-checkstyle` step runs under `jk guard` (and
`jk test -g`) after compile over `src/main/java`, and every finding is a diagnostic — file, line,
message and the rule id — in `target/jk-results.md`, on the terminal, and in the MCP `diagnostics`
an agent reads. `jk build` and `jk test` do not lint: a verb does what its name says, so the
artifact builds and the tests run whatever the style, and the guard judges the code.
`run-on = "build"` in the table puts the step back in every build, under the same cache key. A
clean module is a cache hit on the next guard; a source or rule-set edit re-runs the step and
nothing else does. Checkstyle is not in `[java.dependencies]`: the step fetches `com.puppycrawl.tools:checkstyle`
at its pinned release (`checkstyle-version`, or the release jk pins when you say nothing) into the store and
hashes it into the step's key, with the rule set beside it.

```toml
[java.lint]
checkstyle = "checkstyle.xml"
```

`checkstyle.xml` turns on five rules a formatter cannot decide — `MagicNumber`,
`MissingJavadocMethod`, `NeedBraces`, `FinalClass`, `HideUtilityClassConstructor` — and
`Sample.java` visibly satisfies each. Nothing `jk format` owns (layout, import order, unused
imports) is repeated here.

```sh
jk build     # compiles, tests, packages target/lint-checkstyle-0.0.1-SNAPSHOT.jar (no lint); a second build is up to date
jk run       # 200 -> OK / 400 -> FAIL / 429 -> RETRY / 500 -> RETRY
jk test
jk guard     # the guard rules and lint-checkstyle; a second guard is a cache hit
```

## A finding

Write `classify` the quick way — `if (status < 400) return Outcome.OK;` — and javac, the tests,
`jk build` and `jk test` still pass, but `jk guard` does not:

```text
$ jk guard
src/main/java/demo/Sample.java:40:9: error: 'if' construct must use '{}'s. [NeedBraces]
src/main/java/demo/Sample.java:40:22: error: '400' is a magic number. [MagicNumber]
error: Lint Checkstyle:java:plugin:lint Checkstyle in lint-checkstyle: plugin lint step lint-checkstyle: checkstyle: 2 findings at or above `fail-on = "error"` (2 in all)
jk: ! Guard > Failed to guard lint-checkstyle - took 804ms
```

The rule set says `severity = "error"`, so each finding is an error and the step fails the
guard; `fail-on = "warning"` would fail on warnings too, `fail-on = "never"` reports and passes.
The four-tool variant is [`../all-tools`](../all-tools/).

The `[java.nullness]` table adds `include = ["demo"]`: the sources live in `demo`, outside the group, which is the default package set NullAway checks.
