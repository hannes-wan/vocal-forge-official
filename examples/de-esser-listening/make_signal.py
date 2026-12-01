"""Generate the three-second WAV used in the split-band de-esser exercise."""

import argparse
import math
import struct
import wave
from pathlib import Path


def make_signal():
    rate = 48_000
    samples = bytearray()
    for frame in range(3 * rate):
        t = frame / rate
        beat = t % 1.0
        envelope = min(1.0, max(0.0, (beat - 0.06) / 0.025),
                       max(0.0, (0.90 - beat) / 0.08))
        body = sum(level * math.sin(math.tau * hz * t)
                   for level, hz in [(0.125, 240), (0.074, 480), (0.026, 960)])
        hiss_envelope = min(1.0, max(0.0, (beat - 0.39) / 0.018),
                            max(0.0, (0.65 - beat) / 0.04))
        burst = sum(math.sin(math.tau * (6400 + k * 83) * t + 0.23 * k * k)
                    for k in range(-4, 5)) / 3.0
        level = (0.025, 0.21, 0.025)[int(t)]
        sample = round(32767 * envelope * (body + level * hiss_envelope * burst))
        samples.extend(struct.pack("<h", sample))
    return samples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=Path("three-bursts.wav"))
    args = parser.parse_args()
    try:
        with args.output.open("xb") as stream, wave.open(stream, "wb") as wav:
            wav.setparams((1, 2, 48_000, 0, "NONE", "not compressed"))
            wav.writeframes(make_signal())
    except FileExistsError:
        parser.exit(1, f"{args.output} already exists. Choose a new output path.\n")


if __name__ == "__main__":
    main()
