"""Measure the engine and asset pack in a Godot Web export."""

import argparse
from decimal import Decimal, InvalidOperation
import hashlib
import json
from pathlib import Path
import sys
import zlib


ROLES = {".wasm": "engine", ".pck": "assets"}


def measure(path):
    digest = hashlib.sha256()
    gzip = zlib.compressobj(level=9, wbits=31)
    raw_bytes = 0
    gzip_bytes = 0
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            raw_bytes += len(chunk)
            digest.update(chunk)
            gzip_bytes += len(gzip.compress(chunk))
    gzip_bytes += len(gzip.flush())
    sidecars = {}
    for extension in ("gz", "br"):
        sidecar = path.with_name(f"{path.name}.{extension}")
        if sidecar.is_file():
            sidecars[extension] = sidecar.stat().st_size
    return {
        "file": path.name,
        "role": ROLES[path.suffix.lower()],
        "raw_bytes": raw_bytes,
        "gzip9_bytes": gzip_bytes,
        "sha256": digest.hexdigest(),
        "sidecar_bytes": sidecars,
    }


def parse_budget(value):
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("use a non-negative number of decimal MB")
    if not amount.is_finite() or amount < 0:
        raise argparse.ArgumentTypeError("use a finite, non-negative number of decimal MB")
    return amount


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="one export directory, .wasm or .pck file")
    parser.add_argument("--json", action="store_true", help="print exact byte counts as JSON")
    parser.add_argument("--budget-mb", type=parse_budget,
                        help="exit 1 when the gzip-9 total exceeds this many decimal MB")
    args = parser.parse_args()
    try:
        candidates = sorted(args.path.iterdir()) if args.path.is_dir() else [args.path]
        files = [measure(p) for p in candidates if p.suffix.lower() in ROLES and p.is_file()]
    except OSError as error:
        parser.exit(2, f"{error}\n")
    if not files:
        parser.exit(2, "No .wasm or .pck files found. Use an unpacked export directory or file.\n")

    total = sum(f["gzip9_bytes"] for f in files)
    engine = sum(f["gzip9_bytes"] for f in files if f["role"] == "engine")
    report = {
        "files": files,
        "total_raw_bytes": sum(f["raw_bytes"] for f in files),
        "total_gzip9_bytes": total,
        "engine_share_of_gzip9_percent": round(100 * engine / total, 2),
    }
    exceeded = False
    if args.budget_mb is not None:
        exceeded = Decimal(total).scaleb(-6) > args.budget_mb
        report["budget_mb"] = str(args.budget_mb)
        report["over_budget"] = exceeded

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("          Raw B        Gzip-9 B    File")
        for f in files:
            print(f"{f['raw_bytes']:>15,} {f['gzip9_bytes']:>15,}    {f['file']} ({f['role']})")
            for extension, size in f["sidecar_bytes"].items():
                print(f"    Existing .{extension} file: {size:,} bytes")
        print(f"\nGzip-9 total: {total:,} bytes ({total / 1_000_000:.2f} MB)")
        print(f"Engine share of that total: {report['engine_share_of_gzip9_percent']:.2f}%")
        if args.budget_mb is not None:
            status = "exceeded" if exceeded else "passed"
            print(f"Budget of {args.budget_mb} MB: {status}")
    return 1 if exceeded else 0


if __name__ == "__main__":
    sys.exit(main())
