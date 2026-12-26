"""Reconstruct a known image offline. No device access."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

PATCHES = Path(__file__).resolve().parent / "patches"
VERSIONS = json.loads((PATCHES / "manifest.json").read_text(encoding="utf-8"))
SIZE = 1 << 20


def digest(data):
    return hashlib.sha256(data).hexdigest()


def chain(target):
    steps = []
    while target is not None:
        if target in steps or target not in VERSIONS:
            raise ValueError("Invalid version tree")
        steps.append(target)
        target = VERSIONS[target]["parent"]
    if steps[-1] != "stock":
        raise ValueError("Missing stock root")
    return steps[::-1]


def changes(version):
    with (PATCHES / (version + ".csv")).open(encoding="ascii", newline="") as f:
        reader = csv.reader(f)
        if next(reader, None) != ["offset_hex", "value_hex"]:
            raise ValueError("Unexpected CSV header")
        pairs = [(int(x, 16), int(y, 16)) for x, y in reader]
    last = -1
    for pos, value in pairs:
        if not last < pos < SIZE or not 0 <= value <= 255:
            raise ValueError("Invalid patch entry")
        last = pos
    if len(pairs) != VERSIONS[version]["changes"]:
        raise ValueError("Invalid change count")
    return pairs


def rebuild(source, target):
    if len(source) != SIZE:
        raise ValueError("Expected exactly 1 MiB")
    steps = chain(target)
    sha = digest(source)
    start = next((i for i, v in enumerate(steps) if VERSIONS[v]["sha256"] == sha), None)
    if start is None:
        raise ValueError("Unknown image or wrong branch: " + sha)
    data = bytearray(source)
    for version in steps[start + 1:]:
        for pos, value in changes(version):
            if data[pos] == value:
                raise ValueError("Redundant change")
            data[pos] = value
        if digest(data) != VERSIONS[version]["sha256"]:
            raise ValueError("Hash mismatch at " + version)
    return bytes(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", choices=["E03B", "E04C"])
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        image = rebuild(args.source.read_bytes(), args.target)
        with args.output.open("xb") as f:
            f.write(image)
        if args.output.read_bytes() != image:
            raise ValueError("Readback failed. Discard output.")
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(args.target, digest(image), args.output)


if __name__ == "__main__":
    main()
