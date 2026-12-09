#!/usr/bin/env python3
"""Local chain proxy: browser -> 127.0.0.1:<port> -> upstream proxy -> internet.

Some sandboxed environments reach the internet only through an
authenticated upstream HTTP proxy (given in the https_proxy env var).
Command-line tools handle that proxy fine, but a headless Chromium's
CONNECT tunnel often cannot (auth or IPv6 quirks). This forwarder
accepts plain proxy requests on localhost and relays them upstream,
injecting the Proxy-Authorization header the upstream expects.

Usage:
  python3 chain_proxy.py [port]

Environment:
  CHAIN_PROXY_UPSTREAM  Upstream proxy URL, e.g.
                        http://user:pass@proxy.example.com:3128
                        (falls back to https_proxy / HTTPS_PROXY)
  CHAIN_PROXY_PORT      Listen port (default 18080; CLI arg overrides)

If your environment needs no upstream proxy, you do not need this
script at all — point the browser straight at the internet.
"""
import base64
import os
import select
import socket
import sys
import threading
from urllib.parse import urlparse

UP = urlparse(
    os.environ.get("CHAIN_PROXY_UPSTREAM")
    or os.environ.get("https_proxy")
    or os.environ.get("HTTPS_PROXY")
    or ""
)
UP_HOST, UP_PORT = UP.hostname, UP.port or 3128
AUTH = ""
if UP.username:
    token = base64.b64encode(f"{UP.username}:{UP.password or ''}".encode()).decode()
    AUTH = f"Proxy-Authorization: Basic {token}\r\n"


def relay(a: socket.socket, b: socket.socket) -> None:
    try:
        while True:
            r, _, _ = select.select([a, b], [], [], 120)
            if not r:
                break
            for s in r:
                data = s.recv(65536)
                if not data:
                    return
                (b if s is a else a).sendall(data)
    except OSError:
        pass
    finally:
        for s in (a, b):
            try:
                s.close()
            except OSError:
                pass


def read_headers(sock: socket.socket) -> bytes:
    buf = b""
    while b"\r\n\r\n" not in buf and len(buf) < 65536:
        chunk = sock.recv(4096)
        if not chunk:
            break
        buf += chunk
    return buf


def handle(client: socket.socket) -> None:
    try:
        head = read_headers(client)
        if not head:
            client.close()
            return
        first_line = head.split(b"\r\n", 1)[0].decode("latin-1")
        upstream = socket.create_connection((UP_HOST, UP_PORT), timeout=30)
        if first_line.upper().startswith("CONNECT "):
            target = first_line.split(" ")[1]
            upstream.sendall(
                f"CONNECT {target} HTTP/1.1\r\nHost: {target}\r\n{AUTH}\r\n".encode()
            )
            resp = read_headers(upstream)
            if b" 200 " not in resp.split(b"\r\n", 1)[0]:
                client.sendall(b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
                upstream.close()
                client.close()
                return
            client.sendall(b"HTTP/1.1 200 Connection Established\r\n\r\n")
            relay(client, upstream)
        else:
            # Plain HTTP absolute-URI request: inject auth, forward as-is.
            lines = head.split(b"\r\n")
            if AUTH:
                lines.insert(1, AUTH.strip().encode())
            upstream.sendall(b"\r\n".join(lines))
            relay(client, upstream)
    except OSError:
        try:
            client.close()
        except OSError:
            pass


def main() -> int:
    if not UP_HOST:
        print(
            "error: no upstream proxy configured. Set CHAIN_PROXY_UPSTREAM "
            "or https_proxy, e.g. http://user:pass@proxy.example.com:3128",
            file=sys.stderr,
        )
        return 2
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(
        os.environ.get("CHAIN_PROXY_PORT", "18080")
    )
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        srv.bind(("127.0.0.1", port))
    except OSError as e:
        print(
            f"error: cannot listen on 127.0.0.1:{port} ({e}). "
            "A chain proxy may already be running on that port — that is fine, reuse it.",
            file=sys.stderr,
        )
        return 1
    srv.listen(64)
    print(f"chain proxy on 127.0.0.1:{port} -> {UP_HOST}:{UP_PORT}", flush=True)
    while True:
        client, _ = srv.accept()
        threading.Thread(target=handle, args=(client,), daemon=True).start()


if __name__ == "__main__":
    sys.exit(main())
