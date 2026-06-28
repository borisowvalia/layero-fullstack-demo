"""FastAPI backend for the Layero fullstack-split demo.

The edge routes /api/* on the deploy's host to this container (without stripping
the prefix), so every route is declared under /api. Everything else on the host
is served as the static Vite SPA from S3.
"""
import os
import socket

from fastapi import FastAPI

app = FastAPI()


@app.get("/api/hello")
def hello():
    return {"message": "hello from FastAPI", "served_by": socket.gethostname()}


@app.get("/api/health")
def health():
    return {"ok": True, "port": os.environ.get("PORT")}


@app.get("/api/echo/{value}")
def echo(value: str):
    return {"echo": value}
