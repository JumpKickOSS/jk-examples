# Maven top-20 corpus — results

Generated 2026-12-07 11:38 by `run.py`. Host: AMD Ryzen 9 7900X 12-Core Processor (24 logical CPUs, 30 GiB RAM), fedora-45, kernel 7.3.4-300.fc45.x86_64, not WSL. Host id `d7ad360c1bc7`.

Maven 3.10.2 at `/var/tmp/wsroot/bench/tools/maven/3.10.2/bin/mvn` (pinned in tools.toml; the repo wrapper is not used) with `MAVEN_OPTS=-Xmx3g` (`CORPUS_MAVEN_XMX`, default `3g`). `JAVA_HOME` is the Temurin `jk toolchain ensure jdk =temurin-<N>` gives for the declared level (or `maven_jdk`); if that fails the row is `jdk-unavailable: temurin-<N>` and Maven is not run. Corpus-private local repo `/var/tmp/wsroot/corpus2/.m2`. Each tool builds its own form of the project: Maven the clone's POMs; jk the jk.toml files `jk import` wrote, after the harness deletes every pom.xml, `mvnw` and `.mvn/`. `jk cold` is `jk build --skip-tests --redo` (every action runs again; packages already fetched are verified, not fetched). Wall = seconds. `pass/total` from surefire XML (Maven) and the `Tests:` line of `target/jk-results.md` (jk). Per-step logs and each import report live under `results/<run>/<repo>/`.

The tables, side-by-side and ratchet below use only rows from this host. Rows from another host follow under their own heading and do not enter the ratchet or the delta.

Per-repo argument lists from `repos.toml`, so both sides measure the same reactor: tutorials: `mvn -P default,default-heavy` / `jk import -P default,default-heavy`.

Test subsets from `repos.toml` (`test_classes`), run on both sides because the whole suite outlasts the test cap: floci: 12 classes.

- **run1**: `jk 0.0.0-dev` commit `633bb1fcab64d41c733e3d53de131f7da113e2b2` — /var/tmp/wsroot/bin/jk sha256:76f420b09279c373; /var/tmp/wsroot/bin/jkd sha256:b195fbc3304eb958

## run1

| # | repo | stars | modules | java | import E/W | lock | build | tests jk | tests mvn | mvn cold | mvn warm-clean | mvn no-op | mvn touch | mvn test | jk cold | jk no-op | jk touch | jk test | first failure |
|--:|------|------:|--------:|:----:|:---------:|:----:|:-----:|:--------:|:---------:|--------:|---------------:|----------:|----------:|---------:|--------:|---------:|---------:|--------:|---------------|
| 1 | [iluwatar/java-design-patterns](https://github.com/iluwatar/java-design-patterns) | 94693 | | 21 | not run | | | | | | | | | | | | | | |
| 2 | [macrozheng/mall](https://github.com/macrozheng/mall) | 84774 | | 17 | not run | | | | | | | | | | | | | | |
| 3 | [TheAlgorithms/Java](https://github.com/TheAlgorithms/Java) | 66254 | 1 | 21 | 0/5 | ok | ok | 9745/9745 | 9742/9742 | 6s | 5s | 5s | 5s | 39s | 4s | 0s | 0s | 17s |  |
| 4 | [eugenp/tutorials](https://github.com/eugenp/tutorials) | 37322 | | 17 | not run | | | | | | | | | | | | | | |
| 5 | [keycloak/keycloak](https://github.com/keycloak/keycloak) | 36795 | | 17 | not run | | | | | | | | | | | | | | |
| 6 | [alibaba/nacos](https://github.com/alibaba/nacos) | 33372 | | 17 | not run | | | | | | | | | | | | | | |
| 7 | [xuxueli/xxl-job](https://github.com/xuxueli/xxl-job) | 30557 | 7 | 17 | 0/12 | ok | FAIL | — | no tests ran | 20s | 8s | 7s | 7s | 3s | fail (1s) | skipped | skipped | skipped | [java:javadoc — xxl-job-core] xxl-job-core:java:javadoc: toolchain toolchain:jdk:temurin-25.0.4.1: toolchain toolchain:jdk:temurin-25.0.4.1 is not bound to an install; pom skips tests under Maven |
| 8 | [apolloconfig/apollo](https://github.com/apolloconfig/apollo) | 29807 | | 17 | not run | | | | | | | | | | | | | | |
| 9 | [alibaba/spring-cloud-alibaba](https://github.com/alibaba/spring-cloud-alibaba) | 29171 | | 17 | not run | | | | | | | | | | | | | | |
| 10 | [jenkinsci/jenkins](https://github.com/jenkinsci/jenkins) | 26546 | | 17 | not run | | | | | | | | | | | | | | |
| 11 | [dataease/dataease](https://github.com/dataease/dataease) | 24435 | | 21 | not run | | | | | | | | | | | | | | |
| 12 | [floci-io/floci](https://github.com/floci-io/floci) | 24322 | | 25 | not run | | | | | | | | | | | | | | |
| 13 | [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard) | 22423 | | 25 | not run | | | | | | | | | | | | | | |
| 14 | [infinilabs/analysis-ik](https://github.com/infinilabs/analysis-ik) | 17521 | 4 | 17 | 0/7 | ok | ok (3/4 modules) | 3/22 (fail) | 22/22 | 17s | 3s | 2s | 3s | 2s | 1s | 0s | 0s | fail (1s) | test failure: org.wltea.analyzer.lucene.IKAnalyzerTests#tokenizeCase5_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests) — java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runt |
| 15 | [openzipkin/zipkin](https://github.com/openzipkin/zipkin) | 17460 | | 17 | not run | | | | | | | | | | | | | | |
| 16 | [questdb/questdb](https://github.com/questdb/questdb) | 17323 | | 25 | not run | | | | | | | | | | | | | | |
| 17 | [neo4j/neo4j](https://github.com/neo4j/neo4j) | 17228 | | 21 | not run | | | | | | | | | | | | | | |
| 18 | [cryptomator/cryptomator](https://github.com/cryptomator/cryptomator) | 16142 | | 26 | not run | | | | | | | | | | | | | | |
| 19 | [quarkusio/quarkus](https://github.com/quarkusio/quarkus) | 15888 | | 21 | not run | | | | | | | | | | | | | | |
| 20 | [apache/hadoop](https://github.com/apache/hadoop) | 15661 | | 17 | not run | | | | | | | | | | | | | | |

Measured 3 of 20 selected repos (**partial run**).

`built nothing` / `ok (n/m modules)` = `jk build` exited 0 but the imported workspace covers none / only n of the m poms; a build of nothing does not count in the ratchet.

`no tests ran` = the step exited 0 but no test result was produced (e.g. an aggregator root imported with no sources, or a pom that sets `maven.test.skip`); it never counts as a pass.

`capped` = killed by the 45-minute repo cap; `timeout` = the step's own 20-minute test timeout.

## Skipped (in the same star range, root pom.xml present)

| repo | stars | reason | detail |
|------|------:|--------|--------|
| google/guava | 51904 | needs-jdk-below-17 | source 1.8 |
| dbeaver/dbeaver | 51769 | not-plain-maven | Tycho/Eclipse RCP p2 build |
| apache/dubbo | 41569 | needs-jdk-below-17 | release 8 |
| YunaiV/ruoyi-vue-pro | 39297 | needs-jdk-below-17 | java.version 1.8 |
| alibaba/arthas | 37540 | needs-jdk-below-17 | 1.8 |
| netty/netty | 35058 | needs-jdk-below-17 | maven.compiler.release 8 |
| zxing/zxing | 34093 | needs-jdk-below-17 | java.version 1.8 |
| xkcoding/spring-boot-demo | 34074 | needs-jdk-below-17 | 1.8; demo collection |
| alibaba/easyexcel | 33637 | needs-jdk-below-17 | jdk.version 1.8 |
| binarywang/WxJava | 33092 | needs-jdk-below-17 | 1.8 |
| chinabugotech/hutool | 30271 | needs-jdk-below-17 | compile.version 8 |
| alibaba/canal | 29731 | needs-jdk-below-17 | java_source_version 1.8 |
| alibaba/druid | 28175 | needs-jdk-below-17 | maven.compiler.source 8 |
| crossoverJie/JCSprout | 26837 | needs-jdk-below-17 | java.version 11; notes collection |
| OpenAPITools/openapi-generator | 26739 | needs-jdk-below-17 | 11 |
| qiurunze123/miaosha | 26588 | needs-jdk-below-17 | 1.8 |
| apache/flink | 26335 | needs-jdk-below-17 | target.java.version 11 by default |
| apache/incubator-seata | 26001 | needs-jdk-below-17 | base release 8 with JDK17+/21+/25+ profiles |
| alibaba/fastjson | 25590 | needs-jdk-below-17 | jdk.version 1.5 |
| apache/skywalking | 24953 | needs-jdk-below-17 | maven.compiler.release 11 |
| proxyee-down-org/proxyee-down | 24658 | needs-jdk-below-17 | 1.8 |
| redisson/redisson | 24395 | needs-jdk-below-17 | maven.compiler.release 8 |
| google/gson | 24236 | needs-jdk-below-17 | maven.compiler.release 8 |
| EnterpriseQualityCoding/FizzBuzzEnterpriseEdition | 23855 | needs-jdk-below-17 | source 1.7; parody project |
| alibaba/Sentinel | 23144 | needs-jdk-below-17 | plugin-level release 8 (default-compile 17 for module-info only) |
| apache/rocketmq | 22600 | needs-jdk-below-17 | 1.8 |
| elunez/eladmin | 21911 | needs-jdk-below-17 | java.version 1.8 |
| brettwooldridge/HikariCP | 21216 | needs-jdk-below-17 | compiler source 11 |
| apache/shardingsphere | 20797 | needs-jdk-below-17 | maven.compiler.release=java.version=8 (compiles with JDK 21) |
| mybatis/mybatis-3 | 20443 | needs-jdk-below-17 | java.version 11 |
| linlinjava/litemall | 20358 | needs-jdk-below-17 | java.version 1.8 |
| yudaocode/SpringBoot-Labs | 20128 | tutorial-collection | no declared level; tutorial repo |
| YunaiV/yudao-cloud | 19534 | needs-jdk-below-17 | java.version 1.8 |
| dromara/Sa-Token | 19044 | needs-jdk-below-17 | maven.compiler.release 8 |
| antlr/antlr4 | 19003 | needs-jdk-below-17 | 11 |
| dianping/cat | 18936 | needs-jdk-below-17 | 1.8 |
| justauth/JustAuth | 17519 | needs-jdk-below-17 | 1.8 |
| alibaba/DataX | 17356 | needs-jdk-below-17 | jdk-version 1.8 |
| shuzheng/zheng | 16644 | needs-jdk-below-17 | 1.7 |
| JeffLi1993/springboot-learning-example | 16559 | tutorial-collection | no declared level; tutorial repo |
| dyc87112/SpringBoot-Learning | 15699 | tutorial-collection | tutorial repo |
| Konloch/bytecode-viewer | 15644 | needs-jdk-below-17 | java.version 1.8 |
| zhisheng17/flink-learning | 15097 | tutorial-collection | tutorial repo |

## Ratchet

Current bar (run1), host `d7ad360c1bc7`:

- repos importing with zero Tier-3 errors: **3** / 3
- repos whose `jk lock` succeeds: **3** / 3
- repos whose `jk build --skip-tests` compiles something: **2** / 3
- repos whose `jk test` runs and passes: **1** / 3
- repos whose jk test total equals Maven's: **0** / 3

Rule: a run that lowers any of these counts is a regression; a run that raises one moves the bar.
