# 05-recipes/lint/all-tools — Checkstyle, PMD, SpotBugs and detekt in one module

The four-tool variant of [`../checkstyle`](../checkstyle/): one `[java.lint]` table enables each tool
with its configuration, and each is a cached step after compile under `jk guard` (and `jk test
-g`; `jk build` and `jk test` do not lint, unless `run-on = "build"` puts the steps back) — `lint-checkstyle` and `lint-pmd`
over `src/main/java`, `lint-spotbugs` over the compiled classes against the compile classpath,
`lint-detekt` over `src/main/kotlin`. Every tool's report is read back (Checkstyle's and detekt's
XML, PMD's XML, SpotBugs's `BugCollection`), so a finding is a diagnostic with its rule id in
`target/jk-results.md` and the MCP `diagnostics`, and severity follows the tool: PMD
priorities 1–2 and SpotBugs priority 1 are errors, the rest and detekt's findings warnings.
`fail-on = "error"` (the default) fails the guard on the errors and lets warnings through; a
`<tool>-fail-on` such as `pmd-fail-on = "warning"` (commented in `jk.toml`) sets one tool's own
threshold beside it.

```toml
[java.lint]
checkstyle = "checkstyle.xml"
pmd        = ["pmd.xml"]
spotbugs   = true
detekt     = true
```

None of the tools is in `[java.dependencies]`: each is fetched at its pinned release
(`checkstyle-version`, `pmd-version`, `spotbugs-version`, `detekt-version`, or the release jk
pins for each when the key is absent) into the store and forked on the build JDK. `pmd.xml` is a project
ruleset over PMD's `category/java/bestpractices.xml` minus `SystemPrintln`, since a command-line
program's stdout is its output; detekt runs its default configuration, so `Band.kt` names its
constants (`MagicNumber`) and matches its file name (`MatchingDeclarationName`). The Java and
Kotlin sides are independent: `Sample` is the program, `Band` is what detekt audits.

```sh
jk build     # compiles Java and Kotlin, tests, packages target/lint-all-tools-0.0.1-SNAPSHOT.jar (no lint)
jk run       # 200 -> OK / 400 -> FAIL / 429 -> RETRY / 500 -> RETRY
jk test
jk guard     # the guard rules and the four tools, each its own cached step
jk explain -A  # the guard run's steps: plugin:lint-checkstyle, lint-pmd, lint-spotbugs, lint-detekt among them
```

## A finding per tool

- Drop the braces off an `if` in `Sample.java`: Checkstyle's `NeedBraces` is an error and fails
  `jk guard`.
- Put a `System.out.println` back into `pmd.xml`'s scope by deleting the `<exclude>`: PMD's
  `SystemPrintln` (priority 2) fails the guard.
- Compare two `Integer`s with `==` in `Sample.java`: SpotBugs's `RC_REF_COMPARISON` is a
  high-priority pattern and fails the guard.
- Replace `SUCCESS_FLOOR` with `200` in `Band.kt`: detekt's `MagicNumber` is a warning — reported
  as a diagnostic, and the guard passes under the default `fail-on`; `fail-on = "warning"` fails it.
