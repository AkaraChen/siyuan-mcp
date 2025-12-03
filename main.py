import json
import argparse
from fastmcp import FastMCP
import httpx

parser = argparse.ArgumentParser()
parser.add_argument(
    "--siyuan-base", default="http://localhost:6806", help="Base URL for Siyuan API"
)
args, _ = parser.parse_known_args()

client = httpx.AsyncClient(base_url=args.siyuan_base)
with open("openapi.json", "r", encoding="utf-8") as f:
    openapi_spec = json.loads(f.read())

app = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=client,
)

if __name__ == "__main__":
    app.run()
