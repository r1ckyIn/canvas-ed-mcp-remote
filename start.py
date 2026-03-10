#!/usr/bin/env python3
"""Wrapper script for Render deployment with error logging."""

import os
import sys
import traceback

print(f"Python version: {sys.version}", flush=True)
print(f"PORT: {os.getenv('PORT', 'not set')}", flush=True)
print(f"MCP_TRANSPORT: {os.getenv('MCP_TRANSPORT', 'not set')}", flush=True)

try:
    print("Importing canvas_ed_mcp...", flush=True)
    from canvas_ed_mcp import mcp

    print("Getting streamable HTTP app...", flush=True)
    app = mcp.streamable_http_app()

    port = int(os.getenv("PORT", "8000"))
    print(f"Starting uvicorn on 0.0.0.0:{port}...", flush=True)

    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=port)
except Exception as e:
    traceback.print_exc()
    print(f"FATAL ERROR: {e}", file=sys.stderr, flush=True)
    sys.exit(1)
