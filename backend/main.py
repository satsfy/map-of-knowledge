"""Map of Knowledge: serves the static frontend. No auth, no DB.

ForceHttps -> NoCache middleware order.
"""
import os
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.base import BaseHTTPMiddleware

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"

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
        if request.url.path.startswith("/static/") or request.url.path in ("/", "/concordance"):
            response.headers["Cache-Control"] = "no-store, must-revalidate"
        return response


app.add_middleware(NoCacheMiddleware)
app.add_middleware(ForceHttpsMiddleware)
app.mount("/static", StaticFiles(directory=str(FRONTEND)), name="static")


@app.get("/healthz")
async def healthz():
    return {"ok": True}


def _wants_concordance(request):
    host = request.headers.get("x-forwarded-host", request.headers.get("host", ""))
    return host.split(":")[0].startswith("map2.")


@app.get("/")
async def index(request: Request):
    page = "concordance.html" if _wants_concordance(request) else "index.html"
    return FileResponse(str(FRONTEND / page))


@app.get("/concordance")
async def concordance():
    return FileResponse(str(FRONTEND / "concordance.html"))
