"""Map of Knowledge: serves the static frontend. No auth, no DB.

ForceHttps -> NoCache middleware order.
"""
import json
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.base import BaseHTTPMiddleware

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"

# Field maps get a path of their own (/philosophy and whatever follows it). The
# registry is the same file the frontend reads, so adding one is a data edit.
try:
    FIELD_MAP_PATHS = [m["path"] for m in
                       json.loads((FRONTEND / "data" / "fieldmaps.json").read_text())
                       if m.get("path")]
except (OSError, ValueError, KeyError):
    FIELD_MAP_PATHS = []
_SPA_PATHS = ("/", "/concordance") + tuple(FIELD_MAP_PATHS)

app = FastAPI(title="map-of-knowledge")

_FORCE_HTTPS = os.getenv("FORCE_HTTPS", "1") != "0"


class ForceHttpsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        if (_FORCE_HTTPS and request.method == "GET"
                and not request.url.path.startswith(("/api/", "/static/"))
                and request.url.path != "/healthz"):
            if request.headers.get("x-forwarded-proto", request.url.scheme) == "http":
                return RedirectResponse(str(request.url.replace(scheme="https")), status_code=301)
        return await call_next(request)


class NoCacheMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        if request.url.path.startswith("/static/") or request.url.path in _SPA_PATHS:
            response.headers["Cache-Control"] = "no-store, must-revalidate"
        return response


app.add_middleware(NoCacheMiddleware)
app.add_middleware(ForceHttpsMiddleware)
app.mount("/static", StaticFiles(directory=str(FRONTEND)), name="static")


@app.get("/healthz")
async def healthz():
    return {"ok": True}


@app.get("/")
async def index():
    return FileResponse(str(FRONTEND / "index.html"))


@app.get("/concordance")
async def concordance():
    # same app; the frontend opens the Concordance tab for this path (and for a map2.* host)
    return FileResponse(str(FRONTEND / "index.html"))


def _register_field_maps():
    # one route per registered field map, all serving the same page; the
    # frontend reads location.pathname and opens that map
    for path in FIELD_MAP_PATHS:
        app.add_api_route(path, index, methods=["GET"], name="fieldmap" + path.replace("/", "_"))


_register_field_maps()
