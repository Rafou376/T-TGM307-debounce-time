import argparse
import os
import sys

PATCH_OFFSET = 0x1135
EXPECTED_OFFSET = 0x1134
EXPECTED_BYTES = b"\x74\x02"


def patch(data: bytes, debounce: int) -> bytes:
    found = data[EXPECTED_OFFSET:EXPECTED_OFFSET + 2]
    if found != EXPECTED_BYTES:
        raise ValueError(f"unexpected bytes at 0x{EXPECTED_OFFSET:04x}: {found.hex()}")
    patched = bytearray(data)
    patched[PATCH_OFFSET] = debounce
    return bytes(patched)


def main() -> int:
    parser = argparse.ArgumentParser(description="Patch the T-TGM307 mouse firmware debounce time.")
    parser.add_argument("input", help="firmware dump")
    parser.add_argument("output", help="patched firmware file to write")
    parser.add_argument("-d", "--debounce", type=int, default=0, help="debounce value, 0-255 (default: 0)")
    args = parser.parse_args()

    if not 0 <= args.debounce <= 255:
        parser.error("debounce must be between 0 and 255")

    if os.path.exists(args.output) and os.path.samefile(args.input, args.output):
        parser.error("input and output must be different files")

    with open(args.input, "rb") as f:
        data = f.read()

    try:
        patched = patch(data, args.debounce)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    with open(args.output, "wb") as f:
        f.write(patched)
    print(f"Wrote {args.output} ({len(patched)} bytes, debounce = {args.debounce})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
