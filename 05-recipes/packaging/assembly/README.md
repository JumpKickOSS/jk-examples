# Assembly (fat) jar

`[java.application] assembly = true` makes `jk build` write a runnable **fat jar** beside the
thin one. This sample exists to prove the bundling actually happens, so it has a real
runtime dependency — Apache Commons Codec — and `main` cannot print its line without it.

```text
assembly/
  jk.toml                                # assembly = true; one bundled dep, one provided dep
  jk-lock.toml                           # committed; jk build never re-resolves
  src/main/java/demo/App.java            # prints sha256(text) via commons-codec
  src/test/java/demo/AppTest.java        # locks the digest and the printed line
```

The whole manifest, versions elided (`jk.toml` has the exact pins):

```toml
name = "assembly"
version = "0.0.1"

[java]
group = "com.example"
version = 25

[java.application]
main     = "demo.App"
assembly = true # also writes target/assembly-0.0.1-SNAPSHOT-all.jar

# Bundled into the fat jar — main hashes with it, so the jar cannot run without it.
[java.dependencies]
commons-codec = "…"

# Compile-time only (@NullMarked): present on javac's path, absent from every jar.
[java.provided-dependencies]
jspecify = "…"

[java.test-dependencies]
junit-jupiter = "…"
```

A bare version is an **exact** pin: `jk build` and `jk lock` never move it, while `"latest"`
would move under you — see [version strings](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/manifest.md).

Artifacts are **additive** — the thin jar is always written too:

| Artifact | Size here | Contains |
|----------|-----------|----------|
| `target/assembly-0.0.1-SNAPSHOT.jar` | 2,212 B | project classes only |
| `target/assembly-0.0.1-SNAPSHOT-all.jar` | 421,380 B | project classes **+** commons-codec |

Every build but a release names them for the next release's snapshot, `-SNAPSHOT` after the
declared version; a release build (a clean checkout of the version's tag, `jk release`, `jk publish`)
writes `assembly-0.0.1.jar` and `assembly-0.0.1-all.jar`.

## Run it

Output below is real, captured with `--no-ansi` so it pastes cleanly.

```console
$ jk build -u              # target/assembly-0.0.1-SNAPSHOT.jar and target/assembly-0.0.1-SNAPSHOT-all.jar
info: Java:test Jdk: tests run on temurin-25.0.4.1: assembly
jk: + Build > Build successful. Build up to date - took 577ms

$ jk test -u
info: Java:test Jdk: tests run on temurin-25.0.4.1: assembly
jk: + Test > Tests passed. Build up to date (served from cache) - took 38ms

$ jk assemble -u          # same work, named for the packaging step
jk: + Assemble > Build successful. Build up to date - took 16ms

$ jk run -u
jk: > Run > Build successful. Built project - took 18ms
sha256(assembly-app) = 7b3f920f1dd85d7741b976d4c7e8a075fc6447c3fee820cec387b93ea7499e03
```

The fat jar runs standalone, with arguments, no classpath:

```console
$ java -jar target/assembly-0.0.1-SNAPSHOT-all.jar
sha256(assembly-app) = 7b3f920f1dd85d7741b976d4c7e8a075fc6447c3fee820cec387b93ea7499e03

$ java -jar target/assembly-0.0.1-SNAPSHOT-all.jar hello world
sha256(hello world) = b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
```

Any `sha256sum` agrees, so the bundled codec is doing real work:

```console
$ printf 'assembly' | sha256sum
7b3f920f1dd85d7741b976d4c7e8a075fc6447c3fee820cec387b93ea7499e03  -
```

## The dependency is really inside the jar

```console
$ unzip -l target/assembly-0.0.1-SNAPSHOT-all.jar | grep -E 'demo/App.class|DigestUtils.class'
     1348  02-01-1980 00:00   demo/App.class
    15573  02-01-1980 00:00   org/apache/commons/codec/digest/DigestUtils.class

$ unzip -l target/assembly-0.0.1-SNAPSHOT-all.jar | grep -c 'org/apache/commons/codec/'
285
```

Two things are deliberately **not** in there:

```console
$ unzip -l target/assembly-0.0.1-SNAPSHOT-all.jar | grep -c jspecify
0

$ unzip -l target/assembly-0.0.1-SNAPSHOT-all.jar | grep -c 'META-INF/versions'
0
```

`jspecify` is a `[java.provided-dependencies]` entry — it supplies `@NullMarked` at compile time
and is packaged nowhere. And commons-codec's `META-INF/versions/9/module-info.class` is dropped,
because a JPMS descriptor inside a single classpath jar breaks it. Both are the documented
behaviour in [Packaging](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/packaging.md).

## The failure mode: the thin jar alone

The thin jar carries the same `Main-Class`, so it launches — and then cannot find the class
it never bundled. This is the whole reason the fat jar exists:

```console
$ java -jar target/assembly-0.0.1-SNAPSHOT.jar
Exception in thread "main" java.lang.NoClassDefFoundError: org/apache/commons/codec/digest/DigestUtils
	at demo.App.describe(App.java:16)
	at demo.App.main(App.java:11)
Caused by: java.lang.ClassNotFoundException: org.apache.commons.codec.digest.DigestUtils
	at java.base/jdk.internal.loader.BuiltinClassLoader.loadClass(BuiltinClassLoader.java:580)
	at java.base/java.lang.ClassLoader.loadClass(ClassLoader.java:502)
	... 2 more
```

The thin jar is not broken — it is the artifact you publish, and its consumers resolve
commons-codec from the POM. It is only unusable *alone*.

```console
$ unzip -l target/assembly-0.0.1-SNAPSHOT.jar
Archive:  target/assembly-0.0.1-SNAPSHOT.jar
  Length      Date    Time    Name
---------  ---------- -----   ----
      122  02-01-1980 00:00   META-INF/MANIFEST.MF
        0  02-01-1980 00:00   demo/
     1348  02-01-1980 00:00   demo/App.class
      190  02-01-1980 00:00   demo/package-info.class
        0  02-01-1980 00:00   META-INF/
        0  02-01-1980 00:00   META-INF/sbom/
      687  02-01-1980 00:00   META-INF/sbom/application.cdx.json
---------                     -------
     2347                     7 files
```

## Regenerating the lock

`jk-lock.toml` is committed and `jk build` never re-resolves. After editing a version:

```console
$ jk lock -u
jk-lock.toml is up to date
jk: + Lock > Build successful. Build up to date - took 245ms
```

## Related

[Packaging](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/packaging.md) · [Projects](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/manifest.md) ·
[Lockfile](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/manifest.md#the-lock) · [shrink](../shrink/) adds R8 on top of this.

The `[java.nullness]` table adds `include = ["demo"]`: the sources live in `demo`, outside the group, which is the default package set NullAway checks.
