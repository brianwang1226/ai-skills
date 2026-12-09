#!/usr/bin/env python3
"""Capture a Douyin video's data without login, via a stealth browser.

Opens the iesdouyin share page for a video, lets it redirect to the
video page and start playing, and captures the JSON responses the
page itself requests (the /aweme/v1/web/aweme/detail/ response carries
the play_addr direct link, duration, author and statistics; comment
responses are captured too). Captured bodies are saved as JSON files,
the detail summary is printed, and with --download the video file is
fetched from play_addr.

Usage:
  python3 stealth_cap.py <video-id | share-url> [--download] [--out DIR]

Examples:
  python3 stealth_cap.py 7716885153167052083
  python3 stealth_cap.py "https://v.douyin.com/GhLfajwXMeU/" --download

Environment:
  DOUYIN_PROXY   Proxy for the stealth browser, e.g.
                 http://127.0.0.1:18080 (default). Set to "none" to
                 connect directly. If your environment reaches the
                 internet only through an authenticated upstream
                 proxy, run chain_proxy.py first and keep the default.
  DOUYIN_OUT     Default output directory (default: current directory).

Dependencies: pip install "scrapling[fetchers]" plus the browser
runtime Scrapling needs (see the skill's install section).
"""
import argparse
import json
import os
import re
import sys
import urllib.request

MOBILE_UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 "
    "Mobile/15E148 Safari/604.1"
)


def resolve_video_id(target: str) -> str:
    """Accept a bare video id or any Douyin share URL; return the id."""
    target = target.strip()
    if re.fullmatch(r"\d{10,25}", target):
        return target
    m = re.search(r"/(?:share/)?video/(\d{10,25})", target)
    if m:
        return m.group(1)
    # Short link (v.douyin.com/...): follow the redirect to the share URL.
    req = urllib.request.Request(target, headers={"User-Agent": MOBILE_UA})
    with urllib.request.urlopen(req, timeout=20) as resp:
        final = resp.geturl()
    m = re.search(r"/video/(\d{10,25})", final)
    if not m:
        raise SystemExit(f"error: could not resolve a video id from {target!r} (landed on {final})")
    return m.group(1)


def capture(vid: str, proxy: str | None) -> list[tuple[str, str]]:
    try:
        from scrapling.fetchers import StealthyFetcher
    except ImportError:
        raise SystemExit(
            'error: scrapling is not installed. Run: pip install "scrapling[fetchers]" '
            "and install its browser runtime (see the skill's install section)."
        )
    bodies: list[tuple[str, str]] = []

    def setup(page):
        def on_resp(resp):
            u = resp.url
            if "aweme" in u or "iteminfo" in u or "comment" in u:
                try:
                    body = resp.text()
                    bodies.append((u, body))
                    print("CAP:", u[:160], len(body), flush=True)
                except Exception as e:
                    print("capfail:", u[:100], e, flush=True)

        page.on("response", on_resp)

    def action(page):
        page.wait_for_timeout(12000)
        try:
            page.mouse.click(640, 400)
        except Exception:
            pass
        page.wait_for_timeout(6000)

    kwargs = dict(
        headless=True,
        network_idle=True,
        timeout=90000,
        page_setup=setup,
        page_action=action,
        extra_headers={"User-Agent": MOBILE_UA},
    )
    if proxy:
        kwargs["proxy"] = proxy
    url = f"https://www.iesdouyin.com/share/video/{vid}/"
    last_error = None
    for attempt in (1, 2):
        bodies.clear()
        try:
            page = StealthyFetcher.fetch(url, **kwargs)
            print("status", page.status, "captured", len(bodies))
            return bodies
        except Exception as e:  # page-load timeouts happen under proxy contention
            last_error = e
            print(f"attempt {attempt} failed: {type(e).__name__}: {e}", file=sys.stderr)
    raise SystemExit(
        f"error: stealth capture failed twice ({type(last_error).__name__}). "
        "Check the proxy route (DOUYIN_PROXY / chain_proxy.py) and retry; "
        "avoid running two captures through one chain proxy at once."
    )


def find_detail(bodies: list[tuple[str, str]]) -> dict | None:
    """Return the aweme_detail dict from the captured detail response."""
    for url, body in bodies:
        if "/aweme/detail/" not in url:
            continue
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            continue
        detail = data.get("aweme_detail") or data
        if isinstance(detail, dict) and detail.get("aweme_id"):
            return detail
    return None


def play_url(detail: dict) -> str | None:
    video = detail.get("video") or {}
    play_addr = video.get("play_addr") or {}
    urls = play_addr.get("url_list") or []
    return urls[0] if urls else None


def summarize(detail: dict) -> None:
    author = detail.get("author") or {}
    stats = detail.get("statistics") or {}
    video = detail.get("video") or {}
    duration_ms = video.get("duration") or detail.get("duration")
    print(f"aweme_id : {detail.get('aweme_id')}")
    print(f"desc     : {detail.get('desc', '')[:120]}")
    print(f"author   : {author.get('nickname')} (uid {author.get('uid')})")
    if duration_ms:
        print(f"duration : {duration_ms / 1000:.1f}s")
    print(
        "stats    : "
        f"digg={stats.get('digg_count')} comment={stats.get('comment_count')} "
        f"share={stats.get('share_count')} collect={stats.get('collect_count')}"
    )
    print(f"play_addr: {play_url(detail)}")


def download(url: str, dest: str) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": MOBILE_UA})
    with urllib.request.urlopen(req, timeout=120) as resp, open(dest, "wb") as fh:
        while True:
            chunk = resp.read(1 << 20)
            if not chunk:
                break
            fh.write(chunk)
    print(f"downloaded: {dest} ({os.path.getsize(dest)} bytes)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Capture Douyin video data without login.")
    ap.add_argument("target", help="video id or Douyin share URL")
    ap.add_argument("--download", action="store_true", help="also download the video from play_addr")
    ap.add_argument("--out", default=os.environ.get("DOUYIN_OUT", "."), help="output directory")
    args = ap.parse_args()

    proxy_env = os.environ.get("DOUYIN_PROXY", "http://127.0.0.1:18080")
    proxy = None if proxy_env.lower() == "none" else proxy_env

    vid = resolve_video_id(args.target)
    os.makedirs(args.out, exist_ok=True)
    bodies = capture(vid, proxy)
    for i, (url, body) in enumerate(bodies):
        path = os.path.join(args.out, f"scap-{vid}-{i}.json")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(body)
        print(i, url[:160], len(body), "->", path)

    detail = find_detail(bodies)
    if detail is None:
        print("error: no aweme detail response captured; the page may have been blocked.", file=sys.stderr)
        return 1
    detail_path = os.path.join(args.out, f"detail-{vid}.json")
    with open(detail_path, "w", encoding="utf-8") as fh:
        json.dump(detail, fh, ensure_ascii=False, indent=2)
    print("detail ->", detail_path)
    summarize(detail)

    if args.download:
        url = play_url(detail)
        if not url:
            print("error: detail JSON has no play_addr url", file=sys.stderr)
            return 1
        download(url, os.path.join(args.out, f"douyin-{vid}.mp4"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
