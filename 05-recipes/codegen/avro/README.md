# 05-recipes/codegen/avro — Avro schemas as generated classes

The `[java.avro]` preset runs Avro's `SpecificCompiler` over `src/main/avro` in the generate stage —
one parser shared by every schema, so `UserCreated.avsc` may name the `Role` enum another file
defines — and the generated `com.acme.events` classes join the compile. No compiler jar is in
`[java.dependencies]`: the preset fetches `org.apache.avro:avro-compiler` at `[java.avro] version` into the
store and hashes it into the step's key; `avro` is the runtime the generated classes
read, kept on the compiler's number.

```toml
[java.avro]
version     = "…"           # the avro-compiler release; moves with the runtime pin below
string-type = "String"      # java.lang.String getters instead of CharSequence

[java.dependencies]
avro = "…"
```

The step is `generate-avro` (`jk explain` shows it). A schema edit re-runs it and the compile; an
unchanged schema is a cache hit, so a second `jk build` is up to date.

```sh
jk build     # generates com.acme.events.{Role,UserCreated}, compiles, tests, packages target/avro-events-1.0.0-SNAPSHOT.jar
jk run       # ada@acme.com is ADMIN
jk test      # the record round-trips through Avro binary and its getters are java.lang.String
jk guard
```

`[test] system-properties` sets `org.apache.avro.SERIALIZABLE_PACKAGES` so Avro deserializes the `com.acme.events` classes the tests round-trip; a fresh `jk new` project has no such need.

The `[java.nullness]` table excludes `com.acme.events`: the codegen plugin writes those classes without nullness annotations.
