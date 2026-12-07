# jk results — FAIL

**FAIL** · build · #2 · 1.2s · **exit 1** · jid 7
checkout: /var/tmp/wsroot/corpus2/xxl-job · trigger: cli · jk 0.0.0-dev
tokens ≈ 495

- `xxl-job-core` `java:javadoc`: xxl-job-core:java:javadoc: toolchain toolchain:jdk:temurin-25.0.4.1: toolchain toolchain:jdk:temurin-25.0.4.1 is not bound to an install

Members: 5 (**1 failed**, 4 skipped)
Diagnostics: **1 error**, 3 warnings

## Files

- This report: `/var/tmp/wsroot/corpus2/xxl-job/target/jk-results.md`
- Step log (JSONL, job events): `/var/tmp/wsroot/jkhome/journal/workspaces/xxl-job-01c5c41ebeb1/runs/2/details.jsonl`

## Failures

### java:javadoc — xxl-job-core
```
xxl-job-core:java:javadoc: toolchain toolchain:jdk:temurin-25.0.4.1: toolchain toolchain:jdk:temurin-25.0.4.1 is not bound to an install
```

## Failed steps

| Member | Step | Status | Time |
|---|---|---|---|
| xxl-job-core | `java:javadoc` | FAILED | 1ms |

_5 steps stopped by the failure._

_8 steps skipped._

## Warnings

- `java:compile` `xxl-job-core/src/main/java/com/xxl/job/core/server/EmbedServer.java:55:48` — io.netty.channel.nio.NioEventLoopGroup in io.netty.channel.nio has been deprecated
- `java:compile` `xxl-job-core/src/main/java/com/xxl/job/core/server/EmbedServer.java:56:50` — io.netty.channel.nio.NioEventLoopGroup in io.netty.channel.nio has been deprecated
- `java:compile` `xxl-job-core/src/main/java/com/xxl/job/core/glue/GlueFactory.java:56:56` — newInstance() in java.lang.Class has been deprecated

## Members

| Member | Outcome | Time |
|---|---|---|
| xxl-job-core | FAIL | 574ms |
| xxl-job-admin | SKIPPED | 589ms |
| xxl-job-executor-sample-frameless | SKIPPED | 574ms |
| xxl-job-executor-sample-springboot | SKIPPED | 574ms |
| xxl-job-executor-sample-springboot-ai | SKIPPED | 632ms |

