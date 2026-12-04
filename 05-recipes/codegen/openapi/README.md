# 05-recipes/codegen/openapi — a Spring interface generated from a contract

A Spring Boot module whose API interface is generated from `api/openapi.yaml` by the `[java.openapi]`
preset ([Generate](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/manifest.md)), with `[java.spring-boot]` beside it in the same module: the
generator contributes the `generate-openapi` step, Boot owns the platform BOM and packages the
jar. `GreetingController` implements the generated `GreetingsApi`; the `Greeting` model is
generated too, and both compile into the Boot jar. Nullness is non-null by default: every package is
`@NullMarked`, and only an explicit JSpecify `@Nullable` may be null. `options.useJspecify` makes the
generator emit that vocabulary (Spring Framework 7 deprecated `org.springframework.lang.Nullable`);
NullAway, which the `[java.nullness]` table brings with Error Prone and JSpecify, fails the compile on a
mistake in hand-written code.

```bash
jk build          # generate-openapi runs openapi-generator-cli, javac compiles the interface, boot-jar packs it
jk explain        # the second build shows the generate step as a cache hit
jk run            # GET http://localhost:8080/greetings/Ada
```

Edit the spec — add a property, rename the operation — and the next build regenerates and the
compiler reports what no longer matches.
