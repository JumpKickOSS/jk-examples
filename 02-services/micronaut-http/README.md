# 02-services/micronaut-http — a Micronaut HTTP service

Minimal Micronaut service on the built-in `[java.micronaut]` plugin. It demonstrates:

- `[java.micronaut] version` — the platform BOM is an exact pin, starters are versionless,
  and `jk update` moves the pin.
- `assembly = true` — one runnable fat jar (Maven shade parity).
- A bare `[java.native]` — `jk native` builds a GraalVM executable at `target/hello-http` (about a
  minute and a half; `jk build` stays on the JVM). The plugin supplies Micronaut's native-image
  arguments; Micronaut AOT is not run by JumpKick 0.74 (`jk build` warns `built without [micronaut]
  step micronaut-aot`).
- `[java.image]` on the default base (a JRE of the project's `java`) with `aot-cache = true` — `jk image` writes a shippable container.
- `@MicronautTest` with `@Client("/")` as the smoke test, in the default suite: the one
  `jk test` runs, beside the `integration` suite and the `[test.suites.<tag>]` tiers.
- The house guard baseline (there is no Micronaut guard pack yet).

```sh
jk build
jk test
jk run             # then: curl -s localhost:8080/hello
jk guard
jk image           # optional: an OCI image (no AOT cache in JumpKick 0.74)
jk native          # optional: GraalVM native executable, then ./target/hello-http
```

`src/test/resources/application-test.properties` binds the test server to `localhost`, as
`jk new` writes it. Tests see your shell's environment, and without that line Micronaut calls the
`HOSTNAME` your shell exports; where that name does not resolve to this machine (Fedora and RHEL
export it), the injected client waits on a socket nothing answers.

Optional deploy optimization, not for every edit cycle: `[java.micronaut] aot = true`.
