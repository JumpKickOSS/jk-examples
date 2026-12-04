# 05-recipes/codegen/graphql — GraphQL code generation as a `[java.generate]` recipe

[DGS codegen](https://netflix.github.io/dgs/generating-code-from-schema/) ships a command line
in its core jar, so it needs no preset: one `[java.generate.dgs]` entry runs `CodeGenCli` over the
schema under `src/main/resources/schema`, the types land under `com.acme.graphql.types` and the
typed query builder under `com.acme.graphql.client`, and both join the compile.

```toml
[java.generate.dgs]
tool    = "com.netflix.graphql.dgs.codegen:graphql-dgs-codegen-core:…"
main    = "com.netflix.graphql.dgs.codegen.CodeGenCli"
inputs  = ["src/main/resources/schema/**/*.graphqls"]
args    = ["--output-dir", "${out}", "--package-name", "com.acme.graphql", "--generate-client", "${inputs}"]
discard = ["generated-examples"]   # the CLI's example data fetchers, which need the DGS runtime
```

The tool's runtime closure (Kotlin, Spring context, graphql-java, …) is fetched with it and hashed
into the step's key; `jk-lock.toml` pins the one runtime jar the generated client reads. A schema
edit re-runs the step, an unchanged schema is a cache hit (`jk explain`). The tool and that
runtime jar are one DGS codegen release, and `jk update` moves both.

The built-in `integration` suite and one `[test.suites.<tag>]` per other cost tag make `jk test`
the fast tier and give every tagged test exactly one tier (`jk test -s <tag>`).

```sh
jk build
jk run       # prints a generated type and the query document the client builds
jk test
jk guard
```
