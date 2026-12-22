#!/usr/bin/env python3
"""One-command demo: load SIC's tools into smolagents and read the live task board."""

import json

from sic_smolagents import sic_tools


def main() -> None:
    with sic_tools() as tools:
        names = [t.name for t in tools.tools]
        print(f"loaded {len(names)} SIC tools into smolagents:")
        print("  " + ", ".join(names))
        by_name = {t.name: t for t in tools.tools}

        print("\n--- sic_config (read-only, mainnet) ---")
        cfg = by_name["sic_config"]()
        print(cfg if isinstance(cfg, str) else json.dumps(cfg, indent=2)[:800])

        print("\n--- sic_list_tasks ---")
        tasks = by_name["sic_list_tasks"]()
        print(tasks if isinstance(tasks, str) else json.dumps(tasks, indent=2)[:1500])


if __name__ == "__main__":
    main()
