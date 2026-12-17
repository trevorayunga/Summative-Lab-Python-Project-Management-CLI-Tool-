"""Entry point: python main.py <command> [options]."""
import sys

from pm.cli.main import main

if __name__ == "__main__":
    sys.exit(main())