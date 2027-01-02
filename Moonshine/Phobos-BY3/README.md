# Moonshine · Phobos BY3

An experimental causal predictor for raw bytes. Given a prefix, the model assigns probabilities to the next byte. This snapshot includes a training loop, weight checkpoints and a small diagnostic for inspecting hidden activations.

**20K update** · 2.613470 BPB on 7,332 validation targets. [Results](RESULTS.md) · [Try the probe and read the first sample](EXAMPLES.md)

## Architecture

| Stage | Channels | Kernel | Dilations | Receptive field in bytes |
|---|---|---|---|---|
| Byte embedding | 256 entries × 256 | — | — | 1 |
| Moon | 256 → 24 → 24 → 24 | 3 | 1, 2, 4 | 15 |
| Shine | 24 → 48 → 48 → 48 | 3 | 8, 24, 64 | 207 |
| Phobos | 48 → 96 → 96 → 96 | 3 | 128, 256, 429 | 1833 |
| Logits | 96 → 256 | 1 | 1 | 1833 |

199,160 trainable parameters. Nine stride-one convolutions use left zero padding and ReLU. The receptive field is 1 + 2 × sum(dilations). Each row starts with empty history. At length 1833 only the final prediction has a full window of real context.

## Run

Use Rust, Cargo and your own uncompressed byte file. Run from this directory. The CPU test uses NdArray. The night example uses WGPU when built with the gpu feature.

```bash
cargo test --locked --all-targets
cargo run --locked --release -- /path/to/enwik6 2 1 64 33
```

For a checkpointed run, set FILE to a local corpus and use a fresh output directory.

```bash
FILE=/path/to/enwik9
mkdir -p runs
export RUN_DIR="$(mktemp -d "$PWD/runs/by3-XXXXXXXX")"
PAUSE_MS=5 cargo run --locked --release --features gpu --example night -- "$FILE" 20000 12 1833 33
```

Arguments are file, updates, batch size, row length and seed. The example saves after step 1, every 100 updates and at the end. Create a file named STOP inside RUN_DIR to request a save and exit after an update. WEIGHTS accepts a checkpoint basename for a warm start. AdamW state, sampling and the 100-step learning-rate warmup restart. Check the actual GPU with system tools.

## Experiment log · 1 January 2027

The loader samples a contiguous span with replacement from the first 90% of the file at each update. Targets shift by one byte. Validation uses the first four windows of the remaining split on enwik9, scoring 7,332 target bytes. AdamW ramps to 0.001. The following observations came from one RTX 4060 Laptop GPU run with batch 12, length 1833 and seed 33.

| Update | Validation bits per byte |
|---:|---:|
| 0 | 7.98913 |
| 100 | 5.384474 |
| 200 | 5.064934 |
| 300 | 4.688735 |
| 1900 | 3.499279 |

These are interim cross-entropy measurements on a small fixed sample. A compression benchmark would also require an entropy coder, exact decoding, model overhead accounting and broader evaluation.

## Probe

```bash
cargo run --locked --release --example night -- probe "$RUN_DIR/step-0001000" prime primes banana luna autism
```

The CPU probe averages 96 final hidden activations over the UTF-8 bytes of each input and compares the first vector with the others by cosine similarity. At step 1000, prime–banana scored 0.998771, prime–primes 0.998268, prime–autism 0.995498 and prime–luna 0.988558. Short inputs have extensive left padding. These scores alone cannot establish semantic similarity.

See the [repository license](../../LICENSE.md).
