# x-post-fetch（备份声明）

> **声明**：本目录是 Brian 个人备份，用于 Muse 重置后恢复，**不是 Brian 的原创作品，不出售**。
> - `x_thread.py`：nyanshiba 的 OpenCode 插件 `x-thread`（nyanshiba/harness-bonsai，MIT）的 Python 移植，2026-12-22 加入 syndication 签名修复（签名算法移植自 vercel/react-tweet PR #229，MIT）。
> - `SKILL.md` / `CONNECTOR.md`：本机使用说明，含 muse-xkit（Jonnyhlkw/muse-xkit，MIT）回退路线说明。

## 2026-12-22 修复记录

X 的 syndication 接口（cdn.syndication.twimg.com/tweet-result）约 2026-12-18 起对所有请求返回 403，
除非带 id 派生 token、id 派生签名参数和 `Origin: https://platform.twitter.com` 头。
helper 已发送三者；长文截断或 exit 3 时回退 muse-xkit（FxEmbed）读全文。

## 恢复

- `x_thread.py` 放到 `~/workspace/custom-connectors/custom.x_thread/bin/`
- `SKILL.md` 放到 `~/workspace/custom-skills/x_post_fetch/`
- `CONNECTOR.md` 放到 `~/workspace/custom-connectors/custom.x_thread/`
