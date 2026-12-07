# jk import report

Source: `/var/tmp/wsroot/corpus2/TheAlgorithms-Java/pom.xml`

## Tier 2 — imported with best-effort

These were mapped but you should review the result.

- evaluated as JDK 21 (the oldest LTS at or above the highest declared level, pom.xml: maven.compiler.target 21): <jdk> profile activations and ${java.version} read as on Java 21, never the JDK the import runs on; a .java-version file at the root names another; no profile is active by JDK, OS or property
- versions for org.junit.jupiter:junit-jupiter managed by a BOM imported by this POM
- jacoco-maven-plugin: not imported; run jk test -T for coverage
- lint plugins: became [java.lint]; fail-on sets which severity fails a tool's step
- <source>/<target> without <release>: [java.javac] source-target = true, compiled with -source/-target against the build JDK's API as Maven does (--release would hide the JDK's newer and internal APIs)

