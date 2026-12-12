"""Regenerate every artifact derived from proto/tinywarden.proto."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROTO_DIR = ROOT / "proto"
PROTO = PROTO_DIR / "tinywarden.proto"
PY_OUT = ROOT / "packages/schema/src/tw_schema/gen"
C_OUT = ROOT / "firmware/components/twproto/gen"


def run(*args: str) -> None:
    subprocess.run([sys.executable, *args], check=True, cwd=ROOT)


def main() -> None:
    PY_OUT.mkdir(parents=True, exist_ok=True)
    C_OUT.mkdir(parents=True, exist_ok=True)
    run(
        "-m",
        "grpc_tools.protoc",
        f"-I{PROTO_DIR}",
        f"--python_out={PY_OUT}",
        f"--pyi_out={PY_OUT}",
        str(PROTO),
    )
    (PY_OUT / "__init__.py").write_text("")
    run(
        "-m",
        "nanopb.generator.nanopb_generator",
        "-I",
        str(PROTO_DIR),
        "-D",
        str(C_OUT),
        "-f",
        str(PROTO_DIR / "tinywarden.options"),
        "-q",
        str(PROTO),
    )


if __name__ == "__main__":
    main()
