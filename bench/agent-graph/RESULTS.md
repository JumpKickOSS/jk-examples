# agent-graph — tokens to the answer

Run 2026-12-07 (jk ws-root 2 of 2), jk 0.0.0-dev (jk branch `ws-root`: ranked `jk code query`, JK-82FY2). The project's searchable text is ~98,133 tokens. Each cell is **find / hold**: tokens read until an answer file is named, and until its code has been read. Lower is better; ✓ means the method's own output named the answer file, ✗ that the agent had to open it anyway (counted).

| Task | grep | jk |
|---|---|---|
| weekend-uplift | 855 / 855 ✓ | 1,498 / 1,614 ✓ |
| double-booking | 62,486 / 62,486 ✓ | 1,546 / 1,704 ✓ |
| cancel-rules | 12,057 / 12,057 ✓ | 1,551 / 1,913 ✓ |
| confirmation-fields | 4,199 / 4,199 ✓ | 1,543 / 1,759 ✓ |
| staff-sign-in | 3,537 / 3,537 ✓ | 1,542 / 1,661 ✓ |
| occupancy | 2,552 / 2,552 ✓ | 1,556 / 1,853 ✓ |
| availability-endpoint | 5,460 / 5,460 ✓ | 1,569 / 1,796 ✓ |
| confirmation-codes | 3,529 / 3,529 ✓ | 1,564 / 1,709 ✓ |
| problem-details | 1,012 / 1,012 ✓ | 1,550 / 1,708 ✓ |
| long-stay-discount | 1,051 / 1,051 ✓ | 1,556 / 1,672 ✓ |
| **total** | **96,738 / 96,738** (10/10) | **15,475 / 17,389** (10/10) |

## Ratchet

A later run must not raise jk's totals above **15,475** (find) or **17,389** (hold) tokens, or find fewer than **10** of 10 answers in jk's own output.
