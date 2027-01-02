# What did 199,160 parameters learn?

The first recorded sample began with **faturoteliy**. Look at what follows it. There are paired wiki brackets around a year and fragments of English mixed with invented words.

```text
 faturoteliy, the otsepienttea]]'' | [[1847]] amimiobcior]], at of leaver of the aveames usentibiselcent Kutkert]] ropor Cydcata
```

This 128-byte sample came from **step 9,900**, temperature 0.85 and sampling seed 33. The prefix was the first 1,833 bytes of enwik9 followed by a newline and "A prime number is", keeping the last 1,833 bytes. This sample predates the 20K checkpoint.

## Run a public probe

From the crate directory, set W to the downloaded checkpoint basename, omitting .mpk. Cargo builds the CPU example with Burn 0.21.0.

```bash
W=./step-0020000
cargo run --locked --release --example night -- probe "$W" prime primes banana integer
cargo run --locked --release --example night -- probe "$W" moon Earth table ocean
```

Each line of cosine output compares the first string with another input. The probe averages the final 96 hidden channels over byte positions. Very short inputs use extensive padding. At step 1,000, prime–banana scored 0.998771, slightly above prime–primes at 0.998268. Treat this as a diagnostic of hidden states.

## Which ending was cheaper?

A separate experimental scorer evaluated fixed continuations at **step 11,300**. It used the same enwik9 prefix procedure with each prompt below. Results include each leading space. These observations and the sample above come from a separate inference tool. The public probe only computes hidden vectors and cosines.

| Prompt | Ending A | Bits A | Ending B | Bits B |
|---|---|---:|---|---:|
| The capital of France is | ` Paris` | 22.327 | ` Milan` | 23.558 |
| The Moon orbits the | ` Earth` | 25.506 | ` table` | 18.555 |
| A prime number is | ` a number` | 34.981 | ` a banana` | 36.369 |
| A banana is | ` a number` | 32.253 | ` a banana` | 34.737 |
| The square root of 4 is | ` 2` | 8.044 | ` 3` | 8.177 |

Lower total bits means higher conditional probability for the specified bytes. Each pair has equal byte length. The preference for " a number" persisted when the subject changed to a banana. The model also preferred " table" over " Earth" by about 124 to 1. These hand-picked pairs illustrate failure modes. They cannot establish factual accuracy or reasoning.
