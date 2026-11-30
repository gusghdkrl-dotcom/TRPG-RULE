#!/usr/bin/env python3
"""Run the MCP v2 rulebook checks and export."""

import argparse

import rulebook_v2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check-v2", "export-v2"])
    args = parser.parse_args()

    if args.action == "check-v2":
        rulebook_v2.check()
    else:
        rulebook_v2.export()


if __name__ == "__main__":
    main()
