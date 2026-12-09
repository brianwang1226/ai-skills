# Extract Douyin video data without login

## Try the no-login route first

- Treat every Douyin download or analysis request as a no-login extraction task first, and keep the logged-in browser route as the last resort.

- Ask for the share link or the video id when the user gives only a title or a screenshot, since the share link reaches the video data directly.

- Exhaust text search and share link parsing before you open any logged-in page.

- Drop any route you cannot operate yourself, such as a WeChat mini program, instead of offering it as the plan.

## How the capture works

Douyin's share page (`https://www.iesdouyin.com/share/video/<id>/`) redirects to the video page and plays without login. While it loads, the page requests its own JSON APIs. The `/aweme/v1/web/aweme/detail/` response contains everything needed: the `play_addr` direct video link, duration, author, and statistics. A comment-list response is usually captured too. The trick is to register a response listener **before** the page loads, then let playback start.

Two things block simpler approaches: the static fetcher and bare Playwright get stopped by Douyin's secsdk check, and the detail response never fires. A stealth browser (Scrapling's `StealthyFetcher`) with a mobile user agent gets through.

## Run the capture

This skill ships two scripts in `scripts/`:

- `stealth_cap.py` — resolves a share link or video id, runs the stealth capture, saves every captured JSON, prints the detail summary (title, author, duration, stats, `play_addr`), and with `--download` fetches the video file.
- `chain_proxy.py` — a localhost proxy forwarder. Needed only when your environment reaches the internet through an authenticated upstream proxy that Chromium cannot use directly (see "Proxy setup" below).

```bash
# 1. (Only if your environment needs the chain proxy) start it:
nohup python3 scripts/chain_proxy.py > chain_proxy.log 2>&1 &
sleep 1

# 2. Capture data, and download the video:
python3 scripts/stealth_cap.py "https://v.douyin.com/GhLfajwXMeU/" --download --out ./douyin-out
# A bare video id works too:
python3 scripts/stealth_cap.py 7716885153167052083 --download --out ./douyin-out
```

Outputs in the output directory: `scap-<id>-<n>.json` for every captured response, `detail-<id>.json` for the parsed detail, and `douyin-<id>.mp4` when `--download` is given.

Key points if you reimplement the capture yourself:

- Register the response listener through `page_setup` before navigation, and capture every response whose URL contains `aweme`, `iteminfo` or `comment`.
- Open the share URL with `StealthyFetcher.fetch(..., headless=True, network_idle=True)` and a mobile user agent; wait ~12 s for playback, click once at page center, wait ~6 s more.
- Read `aweme_detail.video.play_addr.url_list[0]` from the detail JSON for the direct link.

## Proxy setup

`stealth_cap.py` reads the proxy from the `DOUYIN_PROXY` environment variable (default `http://127.0.0.1:18080`):

- Direct internet: set `DOUYIN_PROXY=none`.
- Environment with an authenticated upstream proxy (common in sandboxes, where `https_proxy` is set but Chromium's CONNECT tunnel fails): run `chain_proxy.py` first — it forwards `127.0.0.1:18080` to the upstream in `CHAIN_PROXY_UPSTREAM` (falls back to `https_proxy`) with auth injected — and keep the default `DOUYIN_PROXY`.
- A plain working proxy: set `DOUYIN_PROXY` to it directly.

## Download and verify the file

- Download the video from the `play_addr` link and save the captured detail JSON beside it.

- Treat the `play_addr` link as the direct source and verify the result instead of assuming it is watermark-free.

- Check the downloaded file size and duration against the detail JSON before you report success.

- Probe the file or extract a frame when the user asked for a watermark-free copy, and confirm the video plays.

- Deliver the file through your file-hosting route and state its size and duration.

## Fall back in order when extraction fails

- Try a no-login third-party parsing site next, and verify the returned link downloads before you report it.

- Move to the next route after a 403, an empty share shell or an offline parse API instead of retrying the same route.

- Open the logged-in browser route only after the no-login routes fail, and warn first that Douyin can demand identity verification there.

- Report the exact failure and the one step only the user can take when every route fails.

## Alternatives for better results

- Reuse the captured detail JSON for follow-up questions about the same video instead of fetching again.

- Extract frames from the downloaded file for content analysis instead of reopening the video page.

- Ask the user to paste the full share text when a shortened link does not resolve to a video id.

## 安装与验证 (Install & verify)

依赖：Python 3.10+，以及 Scrapling 的抓取组件与浏览器运行时：

```bash
pip install "scrapling[fetchers]"
scrapling install          # 或：playwright install chromium
```

环境变量：`DOUYIN_PROXY`（默认 `http://127.0.0.1:18080`；直连环境设为 `none`）、`DOUYIN_OUT`（可选，默认输出目录）、`CHAIN_PROXY_UPSTREAM`（可选，链式代理的上游，默认读 `https_proxy`）。

冒烟测试：

```bash
python3 scripts/stealth_cap.py --help          # 能打印用法即脚本就绪
python3 scripts/stealth_cap.py 7716885153167052083 --out /tmp/dytest
```

预期：输出里出现若干 `CAP:` 行，最终打印 `detail -> ...` 和视频摘要（标题/作者/时长/统计/play_addr），`/tmp/dytest` 里有 `detail-7716885153167052083.json`。若报 "no aweme detail response captured"，先按 Proxy setup 一节检查代理路线。
