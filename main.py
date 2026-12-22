"""Thin shim so `python main.py` works like the packaged entry point."""

from subjectq.__main__ import main

if __name__ == "__main__":
    main()
