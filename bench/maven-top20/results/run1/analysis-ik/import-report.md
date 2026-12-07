# jk import report

Source: `/var/tmp/wsroot/corpus2/analysis-ik/pom.xml`

## Tier 2 — imported with best-effort

These were mapped but you should review the result.

- evaluated as JDK 21 (the oldest LTS at or above the highest declared level, elasticsearch: maven.compiler.target 21): <jdk> profile activations and ${java.version} read as on Java 21, never the JDK the import runs on; a .java-version file at the root names another; active by JDK, OS or property: core: disable-java8-doclint (jdk [1.8,)) of com.infinilabs:analysis-ik:1.0
- maven-enforcer-plugin not imported; declared by parent org.sonatype.oss:oss-parent:9, inherited by 3 modules
- maven-enforcer-plugin not imported
- core, elasticsearch, opensearch: <source>/<target> without <release>: [java.javac] source-target = true, compiled with -source/-target against the build JDK's API as Maven does (--release would hide the JDK's newer and internal APIs)
- elasticsearch: <resources> <includes>/<excludes> on src/main/resources: not imported; [java.resources] copies whole roots to the classpath root
- elasticsearch: maven-assembly-plugin descriptors elasticsearch/src/main/assemblies/plugin.xml: skipped; only jar-with-dependencies maps (to the fat jar)
- opensearch: maven-assembly-plugin descriptors opensearch/src/main/assemblies/plugin.xml: skipped; only jar-with-dependencies maps (to the fat jar)

