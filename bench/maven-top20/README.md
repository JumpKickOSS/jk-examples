# Maven top-20 corpus

The 20 most-starred Maven-built Java repositories on GitHub, pinned to a SHA, driven through both
their own Maven build and `jk import` → `jk lock` → `jk build` → `jk test`, one repo at a time.
The numbers are a ratchet: [RESULTS.md](RESULTS.md) is regenerated on every run and its last section
states the counts a later run must not lower.

## Layout

| path | what |
|------|------|
| `repos.toml` | the pinned list: `[[repo]]` (selected), `[[skipped]]` (root pom present but excluded, with reason), `[[alternate]]` (next in line) |
| `run.sh` / `run.py` | the harness (Python 3.11+, stdlib only) |
| `tools.toml` | the pinned Maven GA version; a stale pin refuses the run |
| `results/<date>.jsonl` | one row per repo per run, every number and status |
| `results/runN/<repo>/` | per-step logs, `import-report.md` (the `jk import` fidelity report), `jk-results.md` for that run label |
| `results/tier3-reasons.md` | every distinct import ERROR / jk failure reason with the repos it affects — ticket fodder |
| `RESULTS.md` | the summary table + Ratchet section |

Clones live **outside** this repo under `$JK_BENCH_HOME/maven-corpus/<name>/`
(`JK_BENCH_HOME` defaults to `${XDG_CACHE_HOME:-~/.cache}/jk-bench`; override the corpus
directory with `CORPUS_SCRATCH`). The corpus-private Maven local repository is
`$CORPUS_SCRATCH/.m2`, so the first Maven run on a fresh machine really is cold. The pinned Maven is
unpacked under `$JK_BENCH_HOME/tools/maven/<version>`.

The jk under test is `$JK_BIN`, else the `jk` on PATH; `jkd` is the one beside it. Run it in a
private jk home when the machine's owner has one:
`JK_HOME=<home> JK_BIN=<home>/bin/jk ./run.sh …`.

## How the 20 were chosen

`gh search repos --language=java --sort=stars --limit 100` (then `--stars 9000..19040` for the next
page), keeping repos whose default-branch root has a `pom.xml`, and dropping:

- documentation / interview / tutorial collections with no real build (JavaGuide, hello-algo, CS-Notes,
  LeetCode lists, SpringBoot-Labs, springboot-learning-example, …);
- Android apps and anything without a root `pom.xml` (Gradle, Bazel, Make: spring-boot, elasticsearch,
  ghidra, kafka, selenium, RxJava, …);
- Tycho / Eclipse RCP p2 builds (dbeaver);
- repos whose root pom declares Java < 17 (`maven.compiler.source|release|target`, `java.version` and
  friends), marked `needs-jdk-below-17` in `repos.toml`. This is the rule that excludes guava, netty,
  dubbo, arthas, rocketmq, druid, hutool, canal, mybatis-3, gson, redisson, seata, skywalking,
  shardingsphere and Sentinel; jk supports project JDKs 17+ only.

`TheAlgorithms/Java` is an educational collection but has a real single-module Maven build with a large
JUnit suite, so it stays. Every declared level was read from the root pom (or the parent / property it
points at) and is recorded as `java` in `repos.toml`.

## Protocol (per repo, sequential)

Hard cap 45 minutes per repo (`CORPUS_REPO_CAP`); a step that would start after the cap is recorded as
`capped` and the row says `timed out at step X`. Every step's wall time and exit status is recorded.

1. **Clone** `--depth 1` at the pinned SHA (reused if present; the tree is reset to the SHA and
   `git clean -fdx`ed before each side).
2. **Maven**, `MAVEN_OPTS=-Xmx3g` (override with `CORPUS_MAVEN_XMX`), `JAVA_HOME` = the Temurin
   `jk toolchain ensure jdk =temurin-<N>` gives for the declared level (or `maven_jdk`; the `=`
   binds the line, where a bare `21` is a floor a JDK 25 would serve). If that ensure
   fails, the row is `jdk-unavailable: temurin-<N>` and the Maven side is not run — the host JDK
   is not a substitute. The row records `JAVA_HOME` and the first line of `java -version`.
   Plus the repo's `mvn_args` from `repos.toml` when it has any:
   `package -DskipTests` cold → `clean package -DskipTests` (warm clean) → `package -DskipTests` again
   (no-op) → append one comment line to one main `.java` file in the leaf module with the most sources,
   `package -DskipTests` (touch), revert → `test` once with a 20-minute timeout
   (`CORPUS_TEST_CAP`); totals summed from `**/target/surefire-reports/TEST-*.xml`.
   The launcher is the Maven binary pinned in `tools.toml` (latest GA; the harness refuses a stale
   pin unless `--allow-stale-tools`, and refuses a failed latest-GA check unless `--offline-tools`),
   downloaded from Maven Central and checked against the `.sha512` Central publishes beside it.
   The repo's `mvnw` is not used. The binary is called directly so `MAVEN_OPTS` can cap the heap; `JAVA_TOOL_OPTIONS`,
   `_JAVA_OPTIONS` and `JDK_HOME` are stripped so they cannot point the JVM somewhere else.
3. **jk**, on its own form of the project: `jk import pom.xml --report
   results/<run>/<repo>/import-report.md` (Tier 3 = ERROR, Tier 2 = WARNING, counted from the
   report), then the harness deletes every `pom.xml`, `mvnw`, `mvnw.cmd` and `.mvn/` (the row
   counts them, `maven_files_removed`), so nothing after the import reads Maven's files → `jk lock`
   (its own 15-minute cap, `cap=900`; hitting it is `timeout`, distinct from the 45-minute repo cap)
   → `jk build --skip-tests --redo` cold → `jk build --skip-tests` (no-op) → the same touch +
   `jk build --skip-tests` → revert → `jk test` once with the 20-minute timeout; totals from the
   `Tests:` line of `target/jk-results.md`, and the case lines of each member's
   `test-results*/results.jsonl` and `test-results*.live.jsonl` under `target/` (`target/<member>/` in a workspace) as a cross-check (a
   class that passed is in the live report, the rest in the results file). When a jk step fails,
   the reason is taken from `target/jk-results.md`, not the TTY.
4. **Row** appended to `results/<date>.jsonl`; `RESULTS.md` and `results/tier3-reasons.md` re-rendered
   from the latest row of every repo.

Dependent steps are skipped, not faked: if the cold build fails, the no-op / touch / test steps of that
side are `skipped`; if `jk lock` fails, the jk build steps are `skipped`.

The clone is never modified except for the touch (reverted with `git checkout -- <file>`), the Maven
files the jk side deletes, and the files jk itself writes (`jk.toml`, `jk-lock.toml`, `target/`, the
agent files `jk import` adds), which the next run's reset restores and removes.

## Running

```sh
./run.sh                       # all 20, star order: re-measure jk, reuse each repo's last Maven row (--jk-only is the default)
./run.sh --both                # re-measure the Maven side too (run #1 semantics; also used when no Maven row exists yet)
./run.sh --order small-first   # cheapest repos first (fills the table from the cheap end)
./run.sh --only nacos          # one repo (repeatable)
./run.sh --render              # only rewrite RESULTS.md / tier3-reasons.md from rows on disk
./run.sh --skip-mvn            # never run Maven, even when no earlier row exists
./run.sh --fresh-m2            # wipe the corpus .m2 first so Maven cold is cold again
./run.sh --allow-stale-tools   # run a pin older than the latest GA; every row records stale_tools
./run.sh --offline-tools       # run when the latest-GA check cannot reach the network; rows record offline_tools
./run.sh --run run2              # label the rows; every label gets its own table and a side-by-side column
./run.sh --steps import,lock,build --only nacos   # a cold-wall probe: the jk stages named, in protocol order, and no jk test
./run.sh --no-tests            # the same prefix spelled short: import, lock and the three builds, no jk test
```

`--steps` names a prefix of the jk protocol — `import`, `import,lock`, `import,lock,build` or all four
stages — so a probe after the cold, no-op and touch walls pays no test run (about 40 s for a small
repo instead of 60 s). The stages left out are recorded as `not-run` and render as `—`, never as
`skipped`, which stays the word for a step whose prerequisite failed; the row carries the note
`jk steps filtered to …`. The Maven side is untouched by the filter: it is reused from the last row
on this host with the same Maven pin, or measured when none exists (`--skip-mvn` to never run it).

Run labels are how the ratchet compares two jk builds: rows carry `run` (default `run1`, file
`results/<date>.jsonl`; any other label goes to `results/<date>-<label>.jsonl`). `RESULTS.md` renders a
side-by-side table (one column per label, Maven as the fixed reference), a per-label table, and the
Ratchet counts of the latest label with the delta against the previous one. `results/tier3-reasons.md`
is always the latest label's.

Never `jk update` mid-run. Every row records `jk --version` and the commit `jk daemon status`
reports (`identity.commit` in `-O jsonl`, resolved to its full id in `$JK_SRC`), or the release
tag in `$JK_SRC` when the daemon reports none. The run refuses if it cannot derive either the
version or the commit. The sha256 of the `jk` binary and of the `jkd` beside it are recorded, so
two runs' rows are attributable to the exact jk that produced them.
Every row also records `maven_version`, the binary paths used, `maven_xmx`,
`java_home`, `java_version`, and a host block. The host id is the first 12 hex digits of sha256
over cpu model, logical CPUs, RAM GiB rounded, and the OS id (`/etc/os-release` `ID` and
`VERSION_ID`), unless `JK_BENCH_HOST` is set. Rows written with no host id are host `bocabox`.
The side-by-side, the ratchet and `Delta vs runN` compare only rows with the current host id;
other hosts are a separate section and do not move the bar. Maven numbers are reused only from a
previous row on this host measured with the same `maven_version`.
Rows whose Maven side was reused carry `mvn_reused_from = <date of the measured row>` and a `*` in the
table.

`repos.toml` may give a repo a `maven_jdk` when its Maven build demands more than the level its root pom
declares (an enforcer rule, or dependencies compiled for a newer class-file level); jk still imports the
declared level. Run #1 found three such repos (analysis-ik, jenkins, zipkin: all need 21).

`repos.toml` may also give a repo an `import_args` list, which `run.py` appends to `jk import pom.xml`,
and an `mvn_args` list, appended to every `mvn` step of that repo. tutorials declares its modules only
inside profiles that nothing activates on their own (its README says `mvn -Pdefault,default-heavy`), so
it is imported with `-P default,default-heavy` and its Maven side runs with the same `-P`, and the row
measures the reactor on both sides rather than an empty workspace against a build of zero modules. Both
lists are recorded in the row (`import_args`, `mvn_args`) and named above the tables.

A repo whose whole suite outlasts the test cap names a `test_classes` list in `repos.toml`, and both
sides run only those classes (`jk test --select C` for each, `mvn test -Dtest=C,...` with
`-Dsurefire.failIfNoSpecifiedTests=false`), so the row records what ran instead of `timeout`. floci's
suite runs for hours in one JVM by design (fixed ports, TLS proxies); its row runs twelve plain unit
tests of the core package. The list is recorded in the row (`test_classes`), counted above the
tables, and a Maven side measured over another list is never reused for the row.

## What counts, what does not

- A `jk test` or `mvn test` step that exits 0 with zero parsed tests is rendered `no tests ran` and never
  counts as a pass or as "equal totals" (tutorials and dataease root aggregators, poms that set
  `maven.test.skip`).
- A `jk build` that exits 0 but whose imported workspace covers none of the poms is rendered
  `built nothing`; one that covers only some is `ok (n/m modules)`. Only builds that compiled something
  count in the ratchet.
- A step killed by the 45-minute repo cap is `capped`, distinct from a step that hit its own 20-minute
  test timeout (`timeout`).
- `jk cold` is cold on every run: `jk build --skip-tests --redo` runs every action again, whatever
  the action cache holds, while packages already fetched are verified by digest and not fetched again;
  the no-op and touch builds then read the cache that cold build filled. That is the same
  warm-downloads, cold-compilation shape Maven gets from the corpus `.m2`.

## Reading the ratchet

`RESULTS.md` ends with four counts: repos importing with zero Tier-3 errors, repos whose `jk lock`
succeeds, repos whose `jk build --skip-tests` succeeds, repos whose jk test total equals Maven's.
A run that lowers the lock, build or test count is a regression. The import count is read with its
reasons: it falls legitimately when import starts naming a mismatch it had been silent about (a parent
it cannot fetch where it wrote `=unresolved`, a `war` module it would have built as a jar), and that
kind of fall must show up in `results/tier3-reasons.md` as a new reason, not as a repo that stopped
importing. `results/tier3-reasons.md` groups every distinct cause (module prefixes, coordinates,
versions and paths normalized) with the repos it hits — each line is a ticket candidate.

## History

On 2026-12-07 the harness was ported from the Java-only jk to today's jk: `jk toolchain ensure jdk`
for `jk jdk ensure`, Maven fetched from Central for `jk mvn`, `[workspace] members` for `modules`,
`jk build --redo` for a wiped `JK_CACHE_DIR`, `jk test --select` for `--class`, jk's `jk:jsonl` test
reports for its JUnit XML, and the jk side building only what `jk import` wrote. The rows the
Java-only jk produced (run1 to run20, 2026-09-15 to 2026-10-01, Maven 3.9.16) were measured under the
old protocol and were removed with the port; git history keeps them. The lock-vs-Maven diff
(`lockdiff.py`) was removed too: it read each module's closure through `jk tree`, which today's jk
does not have, and the lock it parsed is no longer flat (each member's resolution is a TOML document
under `[pack.java.members]`, without a per-module tree), so it would be a rewrite, not a port.

The port was proved on three repos (run1, 2026-12-07, Maven 3.10.2, jk at 633bb1fc, both sides
measured): TheAlgorithms-Java passes end to end (jk 9745 tests, Maven 9742); xxl-job's jk build
fails in xxl-job-core's javadoc on a JDK found only through `JAVA_HOME` (JK-R6VBD); analysis-ik
builds and its ik-core tests fail on JDK 17 against Lucene built for 21 (JK-80Q1H). The other
seventeen have no row yet.
