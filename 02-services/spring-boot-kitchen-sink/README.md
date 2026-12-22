# 02-services/spring-boot-kitchen-sink — the spring-boot plugin's whole surface

One module, every knob the `[java.spring-boot]` plugin has, plus the core `[java.build-info]` table:

- `version` — the Boot release, an exact pin; the BOM auto-imports and every
  starter is a versionless coordinate it manages.
- `aot = true` — Spring's ahead-of-time processing. `jk native` runs it and links its output into
  the executable; a JVM build does not use it, and `jk build` warns `built without [spring-boot]
  step spring-aot, which runs for jk native only`.
- `aot-jvm-args`, `aot-args`, `include-tools`, `platform` — written out at their defaults so
  every key is in view: flags for the AOT processor's JVM, arguments the app sees under AOT
  processing, the nested `jarmode` tools (`java -Djarmode=tools -jar …`), and whether Boot's
  BOM is imported as the platform.
- `[java.build-info]` — `git.properties` and `META-INF/build-info.properties` in the jar, so the
  actuator's `/info` reports the commit and version the build came from.
- `[java.dev-dependencies] devtools` — declared as Spring's own starters do, never in the jar; `jk dev`
  does not use it: it restarts the program on a change itself.
- `[java.runtime-dependencies] h2` — runtime only.
- The CycloneDX SBOM jk writes into every jar (`META-INF/sbom/application.cdx.json`) is what the
  actuator's `sbom` endpoint serves: `curl -s localhost:8080/actuator/sbom/application`.
- `[java.image]` on the default base (a JRE of the project's `java`) with `aot-cache = true`, which
  JumpKick 0.74 does not train yet (`jk image` warns `built without [java.image] aot-cache`).
- The `cc.jumpkick.guards:spring` pack in `jk-guards.toml`.

```sh
jk build           # layered boot jar at target/kitchen-sink-1.0.0-SNAPSHOT.jar
jk run             # then: curl -s localhost:8080/actuator/info
jk dev             # restarts the app on a change
jk guard
jk image
jk native          # optional: a GraalVM executable, then ./target/kitchen-sink
```

There is no test suite here on purpose — the scenario is the packaging surface; see
[`../petshop`](../petshop/) for Boot tests in a workspace.
