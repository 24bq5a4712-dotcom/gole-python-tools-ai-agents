from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Limits:
    max_decimal_chars: int = int(os.getenv("GOLE_MAX_DECIMAL_CHARS", "10000"))
    max_gole_chars: int = int(os.getenv("GOLE_MAX_GOLE_CHARS", "10000"))
    max_svg_width: int = int(os.getenv("GOLE_MAX_SVG_WIDTH", "4096"))
    max_svg_height: int = int(os.getenv("GOLE_MAX_SVG_HEIGHT", "4096"))
