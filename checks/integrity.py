"""Check a clean copy of the distribution using the Python standard library."""
from hashlib import sha256
from pathlib import Path
import re
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = root / "SHA256SUMS.txt"
    if manifest.is_symlink() or not manifest.is_file():
        raise SystemExit("Missing or symbolic manifest")
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, sep, name = line.partition("  ")
        if (not sep or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or not name or name in expected or name == manifest.name):
            raise SystemExit("Malformed manifest")
        expected[name] = digest
    if not expected:
        raise SystemExit("Empty manifest")

    observed = {}
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if rel.parts[0] == ".git":
            continue
        if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
            raise SystemExit(f"Unexpected link {rel}")
        if path != manifest and path.is_file():
            observed[rel.as_posix()] = sha256(path.read_bytes()).hexdigest()
    if observed != expected:
        for name in sorted(set(expected) | set(observed)):
            if expected.get(name) != observed.get(name):
                state = "missing" if name not in observed else (
                    "extra" if name not in expected else "changed"
                )
                print(state, name, file=sys.stderr)
        return 1
    print(f"PASS. All {len(expected)} files match SHA256SUMS.txt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
