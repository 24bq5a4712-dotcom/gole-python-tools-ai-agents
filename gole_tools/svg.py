from html import escape

from .errors import GoleInputError


def render_svg(gole_text: str, width: int, height: int, limits) -> str:
    if len(gole_text) > limits.max_gole_chars:
        raise GoleInputError(f"gole exceeds the limit of {limits.max_gole_chars} characters")
    if not 16 <= width <= limits.max_svg_width:
        raise GoleInputError(f"width must be between 16 and {limits.max_svg_width}")
    if not 16 <= height <= limits.max_svg_height:
        raise GoleInputError(f"height must be between 16 and {limits.max_svg_height}")

    safe = escape(gole_text, quote=True)
    font_size = max(12, min(height // 2, 96))
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="Gole number">\n'
        '<rect width="100%" height="100%" fill="white"/>\n'
        '<text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" '
        f'font-family="GoleStandard, monospace" font-size="{font_size}">'
        f"{safe}</text>\n"
        "</svg>\n"
    )
