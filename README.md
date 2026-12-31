# Gole Tools for AI Agents via an MCP Server

A Python FastMCP server that exposes decimal/Gole conversion and SVG rendering tools to AI agents.

This project delegates conversion and padding to the official
`@gole-number-system/gole-core` npm package (version 1.0.0). It does not define or
copy a Gole digit mapping.

## Features

- Decimal-to-Gole conversion for exact decimal strings
- Gole-to-decimal conversion for ligature and PUA builds
- Leading-zero and long-identifier preservation
- Ligature/PUA sequence validation
- Safe SVG generation with XML escaping and dimension limits
- Configurable input and output limits
- pytest unit tests for valid, invalid, and oversized inputs
- Windows, Docker, and MCP stdio support

## Requirements

- Windows 10/11 or Linux
- Python 3.12 (Python 3.10+ should work)
- Node.js 24+ recommended
- npm

## Install on Windows

```powershell
py -3.12 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
npm ci
Copy-Item .env.example .env
pytest -v
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Run the MCP server

The server uses MCP stdio:

```powershell
python -m gole_tools.server
```

Example VS Code MCP configuration (`.vscode/mcp.json`):

```json
{
  "servers": {
    "gole-tools": {
      "type": "stdio",
      "command": "C:\\path\\to\\gole-python-tools\\.venv\\Scripts\\python.exe",
      "args": ["-m", "gole_tools.server"],
      "cwd": "C:\\path\\to\\gole-python-tools"
    }
  }
}
```

Use an absolute Windows path and replace `C:\path\to\gole-python-tools` as needed.

## MCP tools

| Tool | Input | Output |
|---|---|---|
| `decimal_to_gole_tool` | decimal string | padded ligature Gole text |
| `gole_to_decimal_tool` | Gole text and optional build | exact decimal text |
| `validate_gole_sequence_tool` | Gole text and optional build | validity and errors |
| `gole_pairs_tool` | ligature Gole text | official digit pairs |
| `render_gole_svg_tool` | ligature Gole text, width, height | SVG document |

## Example MCP agent session

```text
User: Convert customer identifier 000123456789 to Gole, validate it, then render it.

Agent tool call: decimal_to_gole_tool(decimal="000123456789")
Agent result: {"gole":"000123456789"}

Agent tool call: validate_gole_sequence_tool(gole="000123456789", build="ligature")
Agent result: {"valid":true}

Agent tool call: gole_pairs_tool(gole="000123456789")
Agent result: {"pairs":["00","01","23","45","67","89"]}

Agent tool call: render_gole_svg_tool(gole="000123456789", width=800, height=200)
Agent result: {"svg":"<svg ...>"}

Agent tool call: gole_to_decimal_tool(gole="000123456789", build="ligature")
Agent result: {"decimal":"000123456789"}
```

## Limits

Copy `.env.example` to `.env` and adjust if needed:

- `GOLE_MAX_DECIMAL_CHARS`: maximum decimal input length
- `GOLE_MAX_GOLE_CHARS`: maximum Gole input/output length
- `GOLE_MAX_SVG_WIDTH`: maximum SVG width
- `GOLE_MAX_SVG_HEIGHT`: maximum SVG height

Defaults are 10,000 characters and 4,096 pixels. The server also imposes a 10-second
Node bridge timeout.

## Docker

```powershell
docker build -t gole-mcp .
docker run --rm -i gole-mcp
```

The container speaks MCP over stdin/stdout, so it is normally launched by an MCP client.

## Tests

```powershell
pytest -v
```

Tests do not modify or fabricate package results. They assert behavior against real
executions of the official Gole package and real Python validation/rendering code.

## Licence and attribution

The integration code in this repository is MIT licensed. The Gole Number System,
GoleStandard fonts, symbol artwork, Gole Specification, and patent rights are not
MIT-licensed. They are governed by the
[Gole Number System Community Licence v1.0](https://www.esetu.in/gole-number-system/licence).

Commercial use at or above the licence threshold, work for such an organisation,
and government/public-sector deployment require a written licence from
eSetu Solutions Pvt Ltd (`legal@esetu.in`).

When displaying Gole numbers, credit:

> Gole Number System™ by eSetu Solutions Pvt. Ltd. – https://esetu.in

See [LICENSE](LICENSE) for the complete repository notice.

## Source citations

- Official npm registry: https://www.npmjs.com/package/@gole-number-system/gole-core
- Official source repository: https://github.com/gole-number-system/gole-js
- Official package README:
  https://github.com/gole-number-system/gole-js/blob/main/packages/gole-core/README.md
- Official core source:
  https://github.com/gole-number-system/gole-js/tree/main/packages/gole-core/src
- Gole Community Licence:
  https://www.esetu.in/gole-number-system/licence
- FastMCP documentation: https://gofastmcp.com/
- Python: https://www.python.org/
- Docker: https://docs.docker.com/

## AI assistance disclosure

This project was implemented with assistance from GitHub Copilot / an AI coding
assistant using the Copilot SDK in VS Code. The maintainer should review dependencies,
licensing, security behavior, and test results before distribution or deployment.

## Publish to GitHub

From the project directory:

```powershell
git init
git add .
git commit -m "Add Gole Tools MCP server"
git branch -M main
git remote add origin https://github.com/<your-user>/<your-repository>.git
git push -u origin main
```

Create the empty GitHub repository first at https://github.com/new. Do not initialize
it with a README or licence if you are pushing this existing project. Before publishing,
verify your organisation's Gole Community Licence status and the required attribution.
