# Phobos BY3 · enwik9 · 20,000 updates

**2.613470 bits per byte** on the fixed 7,332-byte validation sample. Byte perplexity is 2 raised to this value, or **6.11974**. The final training batch scored 0.96661 BPB. Batch difficulty varies considerably.

| Update | Validation BPB |
|---:|---:|
| 0 | 7.98913 |
| 100 | 5.384474 |
| 200 | 5.064934 |
| 300 | 4.688735 |
| 1,900 | 3.499279 |
| 7,400 | 2.796835 |
| 18,600 | 2.642857 |
| 20,000 | **2.613470** |

## Conditions

- Single RTX 4060 Laptop GPU, WGPU, Rust and Burn 0.21.0. Training source at bciMind/bMind commit 5f5c9a0.
- Raw enwik9, 1,000,000,000 bytes. Training samples contiguous windows with replacement from bytes [0, 900000000). Each batch splits into 12 rows, each with 1,833 next-byte targets and independent left zero padding.
- Seed 33, AdamW, linear 100-update warmup to 0.001, requested sleep 5 ms per update.
- 439,920,000 target positions sampled, including repeats. Final logged rate 224,791.7 targets/s. The run took roughly 32 min 37 s from the training timer start, including checkpoint work and pauses.
- Validation repeatedly scores targets [900000001, 900007333) in four rows. The tiny fixed slice is useful for tracking this run. Generalization to the full held-out region remains unmeasured.

This is predictive cross-entropy. An end-to-end file compression result requires a working entropy coder, exact decoding and accounting for model and framing costs.
