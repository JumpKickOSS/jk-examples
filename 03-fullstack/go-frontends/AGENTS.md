# AGENTS.md

<!-- BEGIN:jumpkick form=2 -->
## JumpKick

`jk` builds and tests this project. On a project of a few files, read and edit as usual, and run the tests once, in the same step as your last edit (`jk test`).
Use `rename` (`jk code rename T.m new`) to rename or move a symbol or `file:path`, `signature` (`jk code signature`) to add or drop parameters, and `usages` (`jk code usages`) for its users, where grep would be slow or unsure.
When `rename` succeeds the task is done: it compiled every use, so no re-read, grep or build is needed; for tests, pass `check`.
<!-- jk rewrites this section; put project rules outside the markers. -->
<!-- END:jumpkick -->
