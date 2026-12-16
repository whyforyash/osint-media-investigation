# One quote, three posts

A reproducible OSINT exercise about a fictional festival. Did 800 people attend? Listen to [A](evidence/A.wav), [B](evidence/B.wav), [C](evidence/C.wav) and [D](evidence/D.wav), then compare the captions in [claims.csv](claims.csv).

**Result** — B and C contain the same 3.328 seconds of A. One caption changes passes issued into attendance. D counts scans at one gate. Total attendance remains unknown.

[Read the walkthrough](one-quote-three-posts.md) · [Open the two-page report](reports/festival-review.pdf)

## Why I built this

While helping a friend review real news coverage, I kept running into the same question. If three posts replay one interview, how many independent accounts do I have?

I gathered links and recordings and used AI to help compare timestamped statements, check how different reports described the same claims and prepare a private 10-page review. I kept open questions separate from findings. For example, two different figures can both be accurate if they describe different transactions.

| Material in the private review | What was covered |
| --- | --- |
| 17 Facebook posts | Audio for 16 and a screenshot with its caption for one |
| 15 supplied YouTube links | Usable captions for 12. Automated captions can mishear names and numbers. |

I kept the original sources and report private. The Python demo came afterward. AI helped generate the implementation and tests. The fictional clips let anyone check one narrow part of the method, finding repeated audio. Deciding whether a caption changes the meaning still takes human judgment.

## Reproduce the findings

From this directory with Python 3.9+ and no extra packages, run

```sh
python3 review.py --check
python3 -m unittest -v
```

Expected console output before the tests

```text
Manifest verified
B.wav in A.wav at 2.891-6.219 s
C.wav in A.wav at 2.891-6.219 s
B.wav = C.wav (identical PCM)
```

## How it works

1. Compare the SHA-256 digest of each complete WAV against the bundled SHA256SUMS. To inspect the values, run `python3 review.py --manifest`. From inside evidence, GNU users can also run `sha256sum -c ../SHA256SUMS`.
2. Decode each WAV with Python's wave module. Compare all six pairs. Search the longer sample stream for the entire shorter one at a two-byte boundary. Divide the first matching frame index by the sample rate to recover the offset.
3. Read the caption alongside the spoken line and surrounding sentences. The CSV assessments are editorial judgments. The script only handles hashes and audio matches.

## Rebuild or extend

Optional fixture generator requires the espeak executable. Run `python3 generate.py` once, then `python3 review.py regenerated`. It refuses to overwrite an existing directory. Speech engine versions may change timings and hashes. Keep the bundled baseline intact.

To try another small folder of synthetic mono 16-bit PCM WAVs, run `python3 review.py path/to/folder`. Use lowercase .wav extensions. The script loads files into memory and compares every pair. It skips mismatched sample rates. Re-encoding or changing volume can defeat exact matching. Short clips of silence can also match by chance. A hash comparison relies on a trusted baseline.

## Scope and credit

Portfolio exercise by Yash with AI assistance for code, test design, analysis and writing. All channels, captions and events were invented for this demo. The samples use eSpeak synthetic speech. No private material is included. Ground truth is built into generate.py, so treat this as a controlled demonstration. The project makes no claim about performance on real media.
