import json
import argparse
from pathlib import Path
from fastmcp import FastMCP
import httpx

parser = argparse.ArgumentParser()
parser.add_argument(
    "--siyuan-base", default="http://localhost:6806", help="Base URL for Siyuan API"
)
parser.add_argument(
    "--token", required=True, help="Authentication token for Siyuan API"
)
args, _ = parser.parse_known_args()

# Use pathlib to find openapi.json relative to this file
current_dir = Path(__file__).parent
openapi_path = current_dir / "openapi.json"

if not openapi_path.exists():
    raise FileNotFoundError(f"Could not find openapi.json at {openapi_path}")

client = httpx.AsyncClient(base_url=args.siyuan_base, headers={"Authorization": f"TOKEN {args.token}"})
with open(openapi_path, "r", encoding="utf-8") as f:
    openapi_spec = json.loads(f.read())

app = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=client,
)

def main():
    app.run()

if __name__ == "__main__":
    main()
