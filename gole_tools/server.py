from fastmcp import FastMCP

from .config import Limits
from .errors import GoleInputError
from .gole_core import decimal_to_gole, gole_pairs, gole_to_decimal, validate_gole
from .svg import render_svg

mcp = FastMCP("Gole Tools for AI Agents")
LIMITS = Limits()


@mcp.tool
def decimal_to_gole_tool(decimal: str) -> dict:
    """Convert an exact decimal string to padded Gole ligature digits."""
    try:
        return {"gole": decimal_to_gole(decimal, LIMITS)}
    except GoleInputError as exc:
        return {"error": str(exc)}


@mcp.tool
def gole_to_decimal_tool(gole: str, build: str = "ligature") -> dict:
    """Convert ligature or PUA Gole text back to a decimal string."""
    try:
        return {"decimal": gole_to_decimal(gole, build, LIMITS)}
    except GoleInputError as exc:
        return {"error": str(exc)}


@mcp.tool
def validate_gole_sequence_tool(gole: str, build: str = "ligature") -> dict:
    """Validate a Gole sequence without rendering or executing markup."""
    try:
        return {"valid": validate_gole(gole, build, LIMITS)}
    except GoleInputError as exc:
        return {"valid": False, "error": str(exc)}


@mcp.tool
def gole_pairs_tool(gole: str) -> dict:
    """Split a ligature Gole sequence into official digit pairs."""
    try:
        return {"pairs": gole_pairs(gole, LIMITS)}
    except GoleInputError as exc:
        return {"error": str(exc)}


@mcp.tool
def render_gole_svg_tool(gole: str, width: int = 800, height: int = 200) -> dict:
    """Render validated Gole text as escaped, safe SVG."""
    try:
        if not validate_gole(gole, "ligature", LIMITS):
            raise GoleInputError("invalid Gole sequence")
        return {"svg": render_svg(gole, width, height, LIMITS)}
    except GoleInputError as exc:
        return {"error": str(exc)}


if __name__ == "__main__":
    mcp.run()
