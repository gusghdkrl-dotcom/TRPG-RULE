#!/usr/bin/env python3
"""TRPG-RULE command line: check and export the rulebook in rules-v2/.

Usage:
    python3 scripts/rulebook.py check-v2   # structure check only
    python3 scripts/rulebook.py export-v2  # check, then write dist/TRPG-RULE-v2-project.zip
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rulebook_v2  # noqa: E402

ACTIONS = {'check-v2': rulebook_v2.check, 'export-v2': rulebook_v2.export}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('action', choices=sorted(ACTIONS))
    ACTIONS[parser.parse_args().action]()
