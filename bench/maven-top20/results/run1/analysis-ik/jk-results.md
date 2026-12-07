# jk results — FAIL

**FAIL** · test · #5 · 899ms · **exit 4** · jid 12
checkout: /var/tmp/wsroot/corpus2/analysis-ik · trigger: cli · jk 0.0.0-dev
tokens ≈ 3673

- `ik-core` `java:test` failed

Members: 3 (**1 failed**)
Tests: **19 failed** · 3 passed (22 total) · _took 140ms_
Diagnostics: 3 warnings

## Files

- This report: `/var/tmp/wsroot/corpus2/analysis-ik/target/jk-results.md`
- Step log (JSONL, job events): `/var/tmp/wsroot/jkhome/journal/workspaces/analysis-ik-2f549e80a328/runs/5/details.jsonl`

## Tests

**14%** pass rate · **19 failures** out of **22** tests · _took 140ms_

| Container | Fail | Skip | Pass | Total |
|---|---|---|---|---|
| org.wltea.analyzer.core.IKArbitratorTests | 0 | 0 | 3 | 3 |
| org.wltea.analyzer.lucene.IKAnalyzerTests | 19 | 0 | 0 | 19 |

### Failed tests
#### org.wltea.analyzer.lucene.IKAnalyzerTests
##### `tokenizeCase5_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)` — _took 137ms_
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at java.base/java.lang.ClassLoader.defineClass1(Native Method)
	at java.base/java.lang.ClassLoader.defineClass(ClassLoader.java:1017)
	at java.base/java.security.SecureClassLoader.defineClass(SecureClassLoader.java:150)
	at java.base/jdk.internal.loader.BuiltinClassLoader.defineClass(BuiltinClassLoader.java:862)
	at java.base/jdk.internal.loader.BuiltinClassLoader.findClassOnClassPathOrNull(BuiltinClassLoader.java:760)
	at java.base/jdk.internal.loader.BuiltinClassLoader.loadClassOrNull(BuiltinClassLoader.java:681)
	at java.base/jdk.internal.loader.BuiltinClassLoader.loadClass(BuiltinClassLoader.java:639)
	at java.base/jdk.internal.loader.ClassLoaders$AppClassLoader.loadClass(ClassLoaders.java:188)
	at java.base/java.lang.ClassLoader.loadClass(ClassLoader.java:525)
	at java.base/java.lang.ClassLoader.defineClass1(Native Method)
	at java.base/java.lang.ClassLoader.defineClass(ClassLoader.java:1017)
	at java.base/java.security.SecureClassLoader.defineClass(SecureClassLoader.java:150)
	at java.base/jdk.internal.loader.BuiltinClassLoader.defineClass(BuiltinClassLoader.java:862)
	at java.base/jdk.internal.loader.BuiltinClassLoader.findClassOnClassPathOrNull(BuiltinClassLoader.java:760)
	at java.base/jdk.internal.loader.BuiltinClassLoader.loadClassOrNull(BuiltinClassLoader.java:681)
	at java.base/jdk.internal.loader.BuiltinClassLoader.loadClass(BuiltinClassLoader.java:639)
	at java.base/jdk.internal.loader.ClassLoaders$AppClassLoader.loadClass(ClassLoaders.java:188)
	at java.base/java.lang.ClassLoader.loadClass(ClassLoader.java:525)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenizeCase5_correctly(IKAnalyzerTests.java:96)
```
##### `tokenize_issue1155_smart_complex_cross_path_offsets_do_not_go_backwards(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.assertOffsetsNeverGoBackwards(IKAnalyzerTests.java:464)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1155_smart_complex_cross_path_offsets_do_not_go_backwards(IKAnalyzerTests.java:432)
```
##### `tokenize_issue1137_exactly_10_digits(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1137_exactly_10_digits(IKAnalyzerTests.java:354)
```
##### `tokenize_issue1137_pure_long_digits(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1137_pure_long_digits(IKAnalyzerTests.java:339)
```
##### `tokenize_issue1137_11_digits(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1137_11_digits(IKAnalyzerTests.java:369)
```
##### `tokenizeCase2_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenizeCase2_correctly(IKAnalyzerTests.java:53)
```
##### `tokenize_issue1137_ik_max_word(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1137_ik_max_word(IKAnalyzerTests.java:414)
```
##### `tokenize_smart_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_smart_correctly(IKAnalyzerTests.java:163)
```
##### `tokenize_max_word_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_max_word_correctly(IKAnalyzerTests.java:143)
```
##### `tokenizeCase4_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenizeCase4_correctly(IKAnalyzerTests.java:82)
```
##### `tokenize_smart_long_repeated_words_performance(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_smart_long_repeated_words_performance(IKAnalyzerTests.java:301)
```
##### `tokenize_CN_Quantifier_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenizeWithType(IKAnalyzerTests.java:254)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_CN_Quantifier_correctly(IKAnalyzerTests.java:203)
```
##### `tokenizeCase6_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenizeCase6_correctly(IKAnalyzerTests.java:121)
```
##### `tokenize_issue1155_smart_complex_cross_path_performance(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.assertOffsetsNeverGoBackwards(IKAnalyzerTests.java:464)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1155_smart_complex_cross_path_performance(IKAnalyzerTests.java:452)
```
##### `tokenize_issue1137_order_id(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1137_order_id(IKAnalyzerTests.java:399)
```
##### `tokenizeCase1_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenizeCase1_correctly(IKAnalyzerTests.java:40)
```
##### `tokenize_issue1137_phone_number(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1137_phone_number(IKAnalyzerTests.java:384)
```
##### `tokenize_issue1137_long_digits_with_prefix(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize_issue1137_long_digits_with_prefix(IKAnalyzerTests.java:324)
```
##### `tokenizeCase3_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests)`
```
java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runtime (class file version 65.0), this version of the Java Runtime only recognizes class file versions up to 61.0
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenize(IKAnalyzerTests.java:172)
	at org.wltea.analyzer.lucene.IKAnalyzerTests.tokenizeCase3_correctly(IKAnalyzerTests.java:67)
```

## Failed steps

| Member | Step | Status | Time |
|---|---|---|---|
| ik-core | `java:test` | FAILED | 648ms |

_12 steps cached._

## Warnings

- `java:compile` `core/src/main/java/org/wltea/analyzer/dic/Dictionary.java:434:24` — java.security.AccessController in java.security has been deprecated and marked for removal
- `java:compile` `core/src/main/java/org/wltea/analyzer/dic/Monitor.java:48:17` — java.security.AccessController in java.security has been deprecated and marked for removal
- `java:compile` `core/src/main/java/org/wltea/analyzer/help/PrefixPluginLogger.java:14:64` — unchecked conversion

## Members

| Member | Outcome | Time |
|---|---|---|
| ik-core | FAIL | 804ms |
| elasticsearch-analysis-ik | OK | 2ms |
| opensearch-analysis-ik | OK | 2ms |

