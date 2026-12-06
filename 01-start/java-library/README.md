# 01-start/java-library — a library, packaged the way it is published

`money` is a small value type: an amount in one currency, arithmetic that refuses to mix
currencies, and `allocate(…)`, which splits an amount by ratios without creating or losing a cent.
It starts from `jk new -t library` and adds what a release needs:

| What | Where |
|------|-------|
| Jar, **sources jar** and **javadoc jar** — written by `jk build` because there is no `[java.application]` | `target/` |
| A **POM Maven Central would accept**: name, description, URL, license, developers, SCM | `[publish]` + `description` in `jk.toml` |
| `git.properties` in the jar: commit, branch, dirty flag | `[java.build-info]` |
| A **CycloneDX** and an **SPDX** SBOM of the runtime closure | `jk publish -S` → `target/sbom/` |
| **JSpecify** `@NullMarked` packages; the `library` guard pack checks every package is marked | `package-info.java`, `jk-guards.toml` |
| JUnit 6 with a parameterized property test (allocation sums to the original) | `src/test/java` |

```sh
jk build                 # jar, sources jar, javadoc jar, POM; runs the tests
jk publish -S -U         # dry run at a clean checkout of tag v0.1.0: the bundle and the SBOMs; uploads nothing
../../scripts/publish-dry-run.sh   # the same dry run anywhere else: a copy outside git is a release
jk guard
```

For another project on this machine, `jk install` puts the jar and its POM into the local Maven
repository (jk 0.60 called it `jk snapshot`; JumpKick 0.71 has no `jk snapshot`).

Every build but a release names its outputs `-SNAPSHOT` (`money-0.1.0-SNAPSHOT.jar`), and `jk publish`
refuses a tree that is not a clean checkout of the version's tag. A real release is `jk publish -R
central` there, signed with `[publish] key-file`; see jk's
[packaging docs](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/packaging.md).

## Teaches

- A library is a project with no `[java.application]`; jk then writes the three jars a release carries.
- `[publish]` holds the POM metadata, so `jk.toml` stays the one place the coordinate is described.
- The SBOM comes from the lockfile's runtime rows: what you locked is what you declare you ship.

## Validates

- Sources and javadoc jars beside the main jar, `git.properties` inside it.
- The POM's metadata and dependencies; the dry-run publish bundle and both SBOM formats.
- The `library` guard pack over a `@NullMarked` API.
