import json
import re
import shutil
import subprocess
from pathlib import Path

from .config import Limits
from .errors import GoleInputError

ROOT = Path(__file__).resolve().parent.parent
BRIDGE = ROOT / "gole_bridge.mjs"
DECIMAL_RE = re.compile(r"^[+\-−]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)$")
PUA_RANGE = range(0xE441, 0xE4A5)


def _node() -> str:
    node = shutil.which("node")
    if not node:
        raise GoleInputError("Node.js is required to run the official Gole core package.")
    return node


def _run_bridge(command: str, value: str) -> str:
    try:
        completed = subprocess.run(
            [_node(), str(BRIDGE), command, value],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
    except subprocess.TimeoutExpired as exc:
        raise GoleInputError("Gole conversion timed out.") from exc
    if completed.returncode != 0:
        message = completed.stderr.strip() or "The official Gole core rejected the input."
        raise GoleInputError(message)
    return completed.stdout


def validate_decimal(value: str, limits: Limits) -> None:
    if not isinstance(value, str):
        raise GoleInputError("decimal must be a string")
    if not value:
        raise GoleInputError("decimal must not be empty")
    if len(value) > limits.max_decimal_chars:
        raise GoleInputError(f"decimal exceeds the limit of {limits.max_decimal_chars} characters")
    if not DECIMAL_RE.fullmatch(value):
        raise GoleInputError("decimal must contain digits and an optional decimal point/sign")


def decimal_to_gole(value: str, limits: Limits) -> str:
    validate_decimal(value, limits)
    result = _run_bridge("decimal-to-gole", value)
    if len(result) > limits.max_gole_chars:
        raise GoleInputError(f"Gole output exceeds the limit of {limits.max_gole_chars} characters")
    return result


def validate_gole(value: str, build: str, limits: Limits) -> bool:
    if not isinstance(value, str):
        raise GoleInputError("gole must be a string")
    if not value:
        return False
    if len(value) > limits.max_gole_chars:
        raise GoleInputError(f"gole exceeds the limit of {limits.max_gole_chars} characters")
    if build not in {"ligature", "pua"}:
        raise GoleInputError("build must be 'ligature' or 'pua'")

    if build == "pua":
        if any(ord(char) not in PUA_RANGE and char not in ".+-−" for char in value):
            return False
        padded = _run_bridge("gole-to-padded", value)
    else:
        if not re.fullmatch(r"[+\-−]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", value):
            return False
        padded = value

    unsigned = padded.lstrip("+−-")
    whole = unsigned.split(".", 1)[0]
    fraction = unsigned.split(".", 1)[1] if "." in unsigned else None
    if whole and len(whole) % 2:
        return False
    if fraction is not None and len(fraction) % 2:
        return False
    return bool(re.fullmatch(r"[+\-−]?\d+(?:\.\d+)?", padded))


def gole_to_decimal(value: str, build: str, limits: Limits) -> str:
    if not validate_gole(value, build, limits):
        raise GoleInputError("invalid Gole sequence")
    padded = _run_bridge("gole-to-padded", value) if build == "pua" else value
    sign_match = re.match(r"^([+\-−])", padded)
    sign = "-" if sign_match and sign_match.group(1) in "-−" else ("+" if sign_match else "")
    unsigned = padded.lstrip("+−-")

    if "." in unsigned:
        whole, fraction = unsigned.split(".", 1)
        if len(whole) >= 2 and whole.startswith("0") and not whole.startswith("00"):
            whole = whole[1:]
        if fraction and len(fraction) == 2 and fraction.endswith("0"):
            fraction = fraction[:-1]
        fraction_text = "." + fraction
    else:
        whole = unsigned
        if len(whole) >= 2 and whole.startswith("0") and not whole.startswith("00"):
            whole = whole[1:]
        fraction_text = ""
    return sign + (whole or "0") + fraction_text


def gole_pairs(value: str, limits: Limits) -> list[str]:
    if not validate_gole(value, "ligature", limits):
        raise GoleInputError("invalid Gole sequence")
    return json.loads(_run_bridge("pairs", value))
