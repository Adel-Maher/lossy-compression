"""Section 2: image codec (DPCM + Exp-Golomb).

File format (all bits, written with write_bits):
    header  = width (16 bits) + height (16 bits) + step (16 bits)
              + k (8 bits) + number of data bits (32 bits)
    payload = Exp-Golomb codes of to_unsigned(q), in row-major order

Prediction uses the reconstructed pixel: (0, 0) from 128, first column
from the pixel above, other pixels from the pixel on the left.
"""

import numpy as np

from primitives import (
    exp_golomb_decode,
    exp_golomb_encode,
    quantize,
    read_bits,
    to_signed,
    to_unsigned,
    write_bits,
)


def _prediction(recon, r, c):
    if r == 0 and c == 0:
        return 128
    if c == 0:
        return int(recon[r - 1, 0])
    return int(recon[r, c - 1])


def dpcm_encode(img, step):
    img = np.asarray(img)
    if img.ndim != 2:
        raise ValueError("img must be a 2-D array")
    if step <= 0:
        raise ValueError("step must be positive")

    h, w = img.shape
    q = np.zeros((h, w), dtype=np.int64)
    recon = np.zeros((h, w), dtype=np.uint8)

    for r in range(h):
        for c in range(w):
            pred = _prediction(recon, r, c)
            d = int(img[r, c]) - pred
            q[r, c] = quantize(d, step)
            recon[r, c] = min(255, max(0, pred + int(q[r, c]) * step))

    return q, recon


def dpcm_decode(q, step):
    q = np.asarray(q)
    if q.ndim != 2:
        raise ValueError("q must be a 2-D array")
    if step <= 0:
        raise ValueError("step must be positive")

    h, w = q.shape
    recon = np.zeros((h, w), dtype=np.uint8)

    for r in range(h):
        for c in range(w):
            pred = _prediction(recon, r, c)
            recon[r, c] = min(255, max(0, pred + int(q[r, c]) * step))

    return recon


def encode_image(img, path, setting):
    step = int(setting)
    if step != setting or step <= 0:
        raise ValueError("setting (step) must be a positive integer")

    q, _recon = dpcm_encode(img, step)
    h, w = q.shape
    values = to_unsigned(q).ravel()

    best_bits = None
    best_k = 0
    for k in range(4):
        bits = "".join(exp_golomb_encode(int(v), k) for v in values)
        if best_bits is None or len(bits) < len(best_bits):
            best_bits = bits
            best_k = k

    header = (
        format(w, "016b")
        + format(h, "016b")
        + format(step, "016b")
        + format(best_k, "08b")
        + format(len(best_bits), "032b")
    )
    write_bits(header + best_bits, path)


def decode_image(path):
    bits = read_bits(path)
    if len(bits) < 88:
        raise ValueError("file is too short to contain a header")

    w = int(bits[0:16], 2)
    h = int(bits[16:32], 2)
    step = int(bits[32:48], 2)
    k = int(bits[48:56], 2)

    pos = 88
    values = []
    for _ in range(w * h):
        u, pos = exp_golomb_decode(bits, pos, k)
        values.append(u)

    q = to_signed(np.array(values, dtype=np.int64)).reshape(h, w)
    return dpcm_decode(q, step)
