# 01-start/java-scala-mixed — one module of Java and Scala, imported by Metals through jk's BSP

A single JumpKick module whose `src/main/java` and `src/main/scala` compile in one Zinc session and
reference each other both ways: `Greeting.java` calls the Scala `Greeter`, `Main.scala` reads its
default from `Greeting`. Scala is the manifest's exact pin (`scala = "…"`); JUnit 6 runs
a Java test and a Scala test in the same unit tier.

It demonstrates:

- a mixed module as one BSP build target: `languageIds` name both languages, the target carries the
  `scala` data Metals imports it by (compiler version, binary version, the compiler jars a build
  fetched, the JDK), and `buildTarget/scalacOptions` / `buildTarget/javacOptions` answer with the
  arguments jk's Zinc session passes, the compile classpath and the class directory
- a compile through `buildTarget/compile`, and a Scala type error arriving as `build/publishDiagnostics`
- the test tiers (the built-in `integration` suite plus one `[test.suites.<tag>]` per other cost tag) and the `library` guard pack `jk new` writes (its `@NullMarked` rule reads the Java half)

```sh
jk build                 # compiles both halves, runs the unit tier, packages target/scala-mixed-0.1.0-SNAPSHOT.jar
jk test                  # Tests: 4 passed (4 total) — GreetingTest (Java) and GreeterTest (Scala)
jk run . Ada Grace       # Hello, Ada! / Hello, Grace!
jk guard
jk bsp install           # .bsp/jk.json — what Metals and IntelliJ's BSP discover
./bsp-session.py         # the wire shapes below, from a real `jk bsp serve`
./bsp-session.py --diagnostic   # the same, with a type error dropped in and taken out again
```

## What Metals sees

`jk bsp install` (or `jk ide`) writes the connection file:

```json
{
  "name": "jk",
  "version": "…",
  "bspVersion": "2.1.0",
  "languages": ["java", "scala"],
  "argv": ["jk", "bsp", "serve"]
}
```

Metals reads `.bsp/jk.json` when the folder opens and offers **Import build**; choosing it starts
`jk bsp serve` on stdio and runs the exchange `bsp-session.py` reproduces. Recorded from that server
(long URI arrays folded to their first entries):

`build/initialize` — the server names `scala` among the languages it compiles, tests and runs:

```json
{"displayName": "jk", "version": "…", "bspVersion": "2.1.0",
 "capabilities": {"compileProvider": {"languageIds": ["java", "scala"]},
                  "testProvider": {"languageIds": ["java", "scala"]},
                  "runProvider": {"languageIds": ["java", "scala"]}, "canReload": true}}
```

`workspace/buildTargets` — one target for the module, a Scala target to Metals, tagged `application`
because `[java.application] main` names a main class (Metals offers a run lens on it):

```json
{"id": {"uri": "file:///…/01-start/java-scala-mixed/#scala-mixed"},
 "displayName": "scala-mixed", "baseDirectory": "file:///…/01-start/java-scala-mixed/",
 "tags": ["application"], "languageIds": ["java", "scala"], "dependencies": [],
 "capabilities": {"canCompile": true, "canTest": true, "canRun": true},
 "dataKind": "scala",
 "data": {"scalaOrganization": "org.scala-lang", "scalaVersion": "…", "scalaBinaryVersion": "3",
          "platform": 1,
          "jars": ["file:///…/store/tools/scala/…/lib/asm-….jar",
                   "file:///…/store/tools/scala/…/lib/asm-analysis-….jar", "… 19 more"],
          "jvmBuildTarget": {"javaHome": "file:///…/temurin-25/", "javaVersion": "25…"}}}
```

`buildTarget/scalacOptions` and `buildTarget/javacOptions` — the flags jk's Zinc session passes for
`[java] version = 25`, the same classpath (the Scala library jars first, then the resolved libraries) and the
one class directory both halves compile into:

```json
{"target": {"uri": "file:///…/01-start/java-scala-mixed/#scala-mixed"},
 "options": ["-java-output-version", "25"],
 "classpath": ["file:///…/store/tools/scala/…/lib/scala-library-….jar",
               "file:///…/store/tools/scala/…/lib/scala3-library_3-….jar", "… 12 more"],
 "classDirectory": "file:///…/01-start/java-scala-mixed/target/classes/"}
```

```json
{"target": {"uri": "file:///…/01-start/java-scala-mixed/#scala-mixed"},
 "options": ["--release", "25"],
 "classpath": ["… the same 14 entries …"],
 "classDirectory": "file:///…/01-start/java-scala-mixed/target/classes/"}
```

`buildTarget/compile` answers `{"statusCode": 1}` (OK) on the committed sources. With
`--diagnostic`, `bsp-session.py` writes `Broken.scala` (`val n: Int = "not a number"`) before the
compile and deletes it afterwards; the server publishes the error against the file, at its line and column (zero-based in `range`), before
the result:

```json
{"method": "build/publishDiagnostics",
 "params": {"textDocument": {"uri": "file:///…/src/main/scala/com/example/mixed/Broken.scala"},
            "buildTarget": {"uri": "file:///…/01-start/java-scala-mixed/#scala-mixed"},
            "diagnostics": [{"range": {"start": {"line": 3, "character": 15}, "end": {"line": 3, "character": 15}},
                             "severity": 1,
                             "message": "/…/Broken.scala:4:16: error: Found:    (\"not a number\" : String)\nRequired: Int"}]}}
```

```json
{"id": 5, "result": {"statusCode": 2, "message": "/…/Broken.scala:4:16: error: Found: …"}}
```

With that import in place Metals treats the folder as one Scala target: `Greeting.java` and
`Greeter.scala` are sources of the same target, so go-to-definition on `Greeter` in the Java file
opens the Scala class, and a save recompiles through `buildTarget/compile` with the diagnostics
above rendered in the editor. The transcript is what the server sends; it was recorded with
`bsp-session.py`, not from a Metals session.
