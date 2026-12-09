# Read X Posts and Threads

## Choose the route

- Reach for the bundled helper first whenever the user shares an X or Twitter status URL, or asks what a post says, what a thread says, or whether the full text was retrieved. It needs no browser, no login and no API key — it reads X's public syndication endpoint plus the unauthenticated status page over plain HTTPS.

- Run it from this skill's `scripts/` directory. Give it the URL exactly as the user shared it, because it also accepts mirror (fxtwitter/vxtwitter) and oembed URLs, and bare post IDs.

```bash
python3 scripts/x_thread.py "<url>"
python3 scripts/x_thread.py "<url>" --json     # structured JSON instead of the text digest
```

- Use `--mode post` only when the user wants the single post and speed matters more than completeness. Say that long-form text may be truncated in that mode.

- When a post's substance may live in its images — screenshots of documents, settings, or chat logs are the common case — add `--media`. Photos download (small variant) to `$X_THREAD_MEDIA_DIR/<post id>/` (default `~/x-thread-media`) and their paths are listed in the output. If a saved small copy is not legible, fetch the `medium_url` from the `--json` output for a larger copy. Videos and GIFs are not supported.

- Fall back to your host's browser or social-search tools only when the helper reports the post unavailable, or when the user needs something this route cannot give, such as media viewing or a logged-in view. Name which route actually produced the text when you report back.

## Read the result

- Treat the digest as the post content. The header line gives the author, the post count, the root ID and the start ID, so check that the start ID matches the URL the user shared before summarizing.

- Keep the sections apart when you summarize. The numbered body is the author's own thread, quoted posts are other people's words quoted by the thread, the start path is other authors between the shared post and the root, and replies by others are reactions rather than part of the author's claim.

- Present an article post's body as the article. Its heading lines and any fenced code block are part of the article, so do not drop a code block when the user asked for the full text.

- The digest flags its own gaps. When a build is degraded, it ends with `[x-thread] notes:` lines naming what may be missing. Those lines are part of the result, so relay the limitation they name instead of presenting the digest as complete.

## Handle failures

- Exit codes: `0` ok, `2` bad target (not a status URL or post ID), `3` start post unavailable through this route.

- On exit code 3, check the ID once against the user's URL for a copy mistake. Then report the post as unavailable through this route and offer the browser fallback.

- Network: the helper honors the environment's HTTPS proxy (`https_proxy` / `HTTPS_PROXY`) via a CONNECT tunnel and connects directly when no proxy is configured. If fetches fail in a proxied sandbox, check that the proxy variables are set; do not retry in a loop.

- Never retry the helper in a loop and never widen it into bulk collection. One shared link is one build.

## 安装与验证 (Install & verify)

依赖：Python 3.10+，仅标准库，无第三方包。环境变量（可选）：`X_THREAD_MEDIA_DIR`（图片下载目录，默认 `~/x-thread-media`）、`X_THREAD_DEBUG=1`（写诊断日志到 `$X_THREAD_LOG`，默认 `/tmp/x-thread.log`）。

冒烟测试：

```bash
python3 scripts/x_thread.py "https://x.com/jack/status/20" --mode post
```

预期输出包含 `[x-thread] @jack / 1 post / start=20` 和正文 `just setting up my twttr`，退出码 0。再试一条长串文（默认 thread 模式）确认能拼出整串作者自回复。
