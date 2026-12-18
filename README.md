# lossy-compression

**Course:** Data Compression
**Problem:** 1 — Predictive coding + Exp-Golomb
**Data:** Photos (`DATA = "photos"`)
**Team number:** _(to be confirmed by the project lead)_

## Overview

A lossy compressor that writes compressed bits to a real file and a decoder
that rebuilds the image from that file alone. The method is measured on the
team's own photos and compared against the uniform-quantizer baseline from
the lecture, which it must beat.

## Fixed requirements (from the brief)

- Compressed data is written as bits in a real file; the compression ratio is
  computed from the file size on disk: `CR = 8 × pixels / file bits`.
- Everything counts: the decoder may use only the file, so the header
  (width, height, settings) and any other parameters are stored inside it.
- Every compression step is implemented by the team. Allowed libraries:
  Python, NumPy, OpenCV / imageio / Pillow **only** to read images and resize
  them, and matplotlib. Ready-made compression is not allowed
  (`cv2.imencode`, JPEG/PNG as output, `zlib`, `pickle`, `np.save`,
  scikit-learn/SciPy k-means, …).
- Required top-level names in the submission file (exact names/parameters):
  `TEAM`, `PROBLEM (= 1)`, `DATA (= "photos")`, `SETTINGS` (at least 5
  values), and the functions `write_bits`, `read_bits`, `encode_image`,
  `decode_image`.
- Baseline: uniform quantizer with `k = 1…7` bits per pixel,
  `step = 256 / 2^k`. The method must beat it on the rate–distortion curve.

## Data

- At least 20 photos taken by the team, of at least 4 types (outdoor, indoor,
  text/documents, low light, …).
- Converted to grayscale (8 bits per pixel); resized so the long side is at
  most 512 pixels.
- No photos of people without their agreement, and nothing private.
- The full dataset is uploaded to Drive (link recorded in `data/`).
- Known limitation (state in the report): the file header stores width,
  height, and step in 16-bit fields, so values above 65535 are not
  representable — irrelevant at this dataset's ≤512 px size.

## Repository Structure

```
.
├── src/       # codec modules during development     — Sections 1–2
├── data/      # dataset preparation and inventory   — Section 3
├── results/   # measurements and plots              — Section 4
├── docs/
│   └── report.pdf                                  — Section 4
└── README.md
```

## Collaboration

- Section assignments are made by the project lead.
- Each member works in a fork of this repository and submits changes to the
  project lead.
- The project lead reviews submissions and either accepts them or requests
  modifications.
- The final single submission file (`team_<number>.py` or
  `team_<number>.ipynb`) is assembled from the accepted sections before
  submission.

## Submission

1. `team_<number>.py` or `team_<number>.ipynb` — one file with everything.
2. Report (PDF, at most 6 pages) — data thumbnails, rate–distortion curve
   against the baseline (whole dataset and per type), CR/RMSE table for every
   setting, answers to the report questions, and who did what.
3. Dataset — Drive link.

## Work Breakdown

| Section | Title | Issue |
|---|---|---|
| 1 | Bitstream & Coding Primitives | [#1](../../issues/1) |
| 2 | Image Codec (DPCM + Exp-Golomb) | [#2](../../issues/2) |
| 3 | Dataset Preparation (Photos) | [#3](../../issues/3) |
| 4 | Baseline, Measurement, Final Assembly & Report | [#4](../../issues/4) |
