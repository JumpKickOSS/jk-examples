# Tier-3 reasons (import ERRORs and jk failures), grouped — run1

Generated 2026-12-07 11:38. Module prefixes, coordinates, versions and paths are normalized so one line = one distinct cause = one ticket candidate.

## import Tier 3 (not imported)

_none_

## jk lock failure

_none_

## jk build failure

- (1) G:A: toolchain G:A: toolchain G:A is not bound to an install  
  repos: xxl-job

## jk test failure

- (1) test failure: org.wltea.analyzer.lucene.IKAnalyzerTests#tokenizeCase5_correctly(org.wltea.analyzer.lucene.IKAnalyzerTests) — java.lang.UnsupportedClassVersionError: org/apache/lucene/analysis/Analyzer has been compiled by a more recent version of the Java Runt  
  repos: analysis-ik

## Maven-side failure (for context)

_none_
