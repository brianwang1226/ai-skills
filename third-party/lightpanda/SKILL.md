# Lightpanda 无头浏览器

Lightpanda 是用 Zig 从零开发、专为 AI Agent 设计的开源无头浏览器（非 Chromium fork），官方宣称处理 100 个网页约 5 秒/123MB 内存（Chrome 约 46 秒/2GB）。适合批量抓取公开网页正文，省内存；登录态、复杂交互、验证码页面仍用真 Chrome（Brian 的 Chrome / 云浏览器）。

## 来源与归属

- 上游仓库：https://github.com/lightpanda-io/browser （43.6k stars，2026-12-22 查；AGPL-3.0）
- 本技能只是调用说明，非本人作品；二进制为上游官方 release v1.0.10（2026-12-18 发布）`lightpanda-x86_64-linux`，位于 `~/workspace/tools/lightpanda/lightpanda`（75MB，sha256 `72b2d02b9deddbd168e9aef5ee57636fd016585413d26f6d5846d48944343e82`）。
- 审计记录（2026-12-22）：官方仓库 2023-02 创建、持续活跃推送；只下载官方 release 二进制，未运行任何第三方脚本；无账号、无 key、无遥测配置。AGPL-3.0：自用抓取无碍，不要把改版作为闭源服务对外提供。

## 怎么用

```bash
# 抓正文转 Markdown（最常用）
~/workspace/tools/lightpanda/lightpanda fetch --dump markdown <url>

# 多 URL 批量（必须 --json）
~/workspace/tools/lightpanda/lightpanda fetch --json --dump markdown <url1> <url2>

# 其他输出：html / semantic_tree_text / structured_data / png / pdf
~/workspace/tools/lightpanda/lightpanda fetch --dump semantic_tree_text <url>

# 只取某个元素
~/workspace/tools/lightpanda/lightpanda fetch --dump markdown --dump-selector "article" <url>
```

- 默认 `--wait-ms 5000`，单页约 6 秒；静态页可调小 `--wait-ms 1000` 提速，JS 重的页面调大或用 `--wait-selector`。
- `--strip-mode clutter` 去杂质只留主内容；`--obey-robots` 遵守 robots.txt；`--http-proxy` 走代理。
- CDP 服务模式：`lightpanda serve`（WebSocket CDP，可接 Playwright/Puppeteer）；MCP 模式：`lightpanda mcp`。
- 细节看 `lightpanda help fetch`。

## 实测（2026-12-22）

- `fetch --dump markdown https://example.com`：正文完整，约 6.1 秒（含默认 5 秒等待）。
- `fetch --dump markdown https://news.ycombinator.com`：首页条目/分数/评论数完整，约 6.9 秒。

## 边界

- 无登录态：需要账号的页面（抖音、闲鱼、X 登录墙等）不要用它，用 Brian 的 Chrome。
- Beta 阶段，个别站点 JS 兼容性可能不全；抓不到时回退 browser.open / 真 Chrome，并如实说明。
- 批量抓取控制频率，尊重目标站 robots 与条款，不做绕过付费墙/验证码的用途。
