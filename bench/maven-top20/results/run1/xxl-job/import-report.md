# jk import report

Source: `/var/tmp/wsroot/corpus2/xxl-job/pom.xml`

## Tier 2 — imported with best-effort

These were mapped but you should review the result.

- evaluated as JDK 17 (the oldest LTS at or above jk's floor 17; the highest declared level is xxl-job-core: maven.compiler.target 17): <jdk> profile activations and ${java.version} read as on Java 17, never the JDK the import runs on; a .java-version file at the root names another; no profile is active by JDK, OS or property
- maven-gpg-plugin not imported; declared by root pom.xml, inherited by 5 modules
- central-publishing-maven-plugin not imported; declared by root pom.xml, inherited by 5 modules
- parent dependencyManagement: 15 unused pins moved to the root's [java.managed-dependencies] (org.slf4j:slf4j-reload4j, org.mybatis.spring.boot:mybatis-spring-boot-starter, com.mysql:mysql-connector-j, …)
- xxl-job-core: versions for org.slf4j:slf4j-api, jakarta.annotation:jakarta.annotation-api, io.netty:netty-codec-http, com.google.code.gson:gson, com.xuxueli:xxl-tool, org.apache.groovy:groovy, org.springframework:spring-context, org.junit.jupiter:junit-jupiter-engine managed by workspace parent com.xuxueli:xxl-job:3.5.0-SNAPSHOT
- xxl-job-core, xxl-job-admin, xxl-job-executor-samples/xxl-job-executor-sample-frameless and 2 more: <source>/<target> without <release>: [java.javac] source-target = true, compiled with -source/-target against the build JDK's API as Maven does (--release would hide the JDK's newer and internal APIs)
- xxl-job-admin: versions for org.springframework.boot:spring-boot-starter-web, org.springframework.boot:spring-boot-starter-test, org.springframework.boot:spring-boot-starter-freemarker, org.springframework.boot:spring-boot-starter-mail, org.springframework.boot:spring-boot-starter-actuator managed by a BOM imported by workspace parent com.xuxueli:xxl-job:3.5.0-SNAPSHOT
- xxl-job-admin: versions for org.mybatis.spring.boot:mybatis-spring-boot-starter, com.mysql:mysql-connector-j, com.xuxueli:xxl-job-core, com.xuxueli:xxl-sso-core managed by workspace parent com.xuxueli:xxl-job:3.5.0-SNAPSHOT
- xxl-job-executor-samples/xxl-job-executor-sample-frameless: versions for org.slf4j:slf4j-reload4j, org.junit.jupiter:junit-jupiter-engine, com.xuxueli:xxl-job-core managed by workspace parent com.xuxueli:xxl-job:3.5.0-SNAPSHOT
- xxl-job-executor-samples/xxl-job-executor-sample-springboot, xxl-job-executor-samples/xxl-job-executor-sample-springboot-ai: versions for org.springframework.boot:spring-boot-starter-web, org.springframework.boot:spring-boot-starter-test managed by a BOM imported by workspace parent com.xuxueli:xxl-job:3.5.0-SNAPSHOT
- xxl-job-executor-samples/xxl-job-executor-sample-springboot: versions for com.xuxueli:xxl-job-core managed by workspace parent com.xuxueli:xxl-job:3.5.0-SNAPSHOT
- xxl-job-executor-samples/xxl-job-executor-sample-springboot-ai: versions for com.xuxueli:xxl-job-core, org.springframework.ai:spring-ai-starter-model-ollama, org.springframework.ai:spring-ai-starter-model-openai, io.github.imfangs:dify-java-client managed by workspace parent com.xuxueli:xxl-job:3.5.0-SNAPSHOT

