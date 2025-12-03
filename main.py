import json
from fastmcp import FastMCP
import httpx

client = httpx.AsyncClient(base_url="http://localhost:6806")
with open("openapi.json", "r", encoding="utf-8") as f:
    openapi_spec = json.loads(f.read())

app = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=client,
)

if __name__ == "__main__":
    app.run()
