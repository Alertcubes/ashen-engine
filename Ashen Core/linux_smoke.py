#!/usr/bin/env python3
"""Minimal Linux smoke-test runner for Ashen Core (leaves Windows release checks untouched)."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify Ashen Core rendering & tests on Linux.")
    parser.add_argument("--output-dir", default="/tmp/ashen-linux-smoke", help="Directory for test PNG output")
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    src = str(HERE / "src")
    env["PYTHONPATH"] = f"{src}:{env['PYTHONPATH']}" if env.get("PYTHONPATH") else src

    print("=== Device info ===")
    subprocess.run(
        [
            sys.executable, "-c",
            "from ashen_core import Renderer\n"
            "with Renderer(640, 360) as r:\n"
            "    print(r.device)",
        ],
        env=env, check=True,
    )

    print("=== Unit & shadow receiver tests ===")
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], cwd=HERE, env=env, check=True)

    print("=== Ordered tests ===")
    subprocess.run([sys.executable, "-m", "unittest", "test_ordered.py", "-v"], cwd=HERE, env=env, check=True)

    still = out_dir / "linux-meridian.png"
    print(f"=== Sample render: {still} ===")
    subprocess.run(
        [sys.executable, "-m", "ashen_core", "render", "meridian", "--time", "2.5", "--output", str(still)],
        env=env, check=True,
    )
    print(f"SMOKE_OK: {still} ({still.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
