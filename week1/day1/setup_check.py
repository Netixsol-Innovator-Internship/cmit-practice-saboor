"""Verify the local Python environment for Day 1."""

import importlib.util
import sys


def main() -> int:
    checks = {
        "Python 3": sys.version_info.major == 3,
        "Virtual environment": sys.prefix != sys.base_prefix,
        "pip available": importlib.util.find_spec("pip") is not None,
    }
    print("Day 1 setup check")
    print(f"Python version: {sys.version.split()[0]}")
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}  {name}")
    success = all(checks.values())
    print(f"Overall: {'PASS' if success else 'FAIL'}")
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
