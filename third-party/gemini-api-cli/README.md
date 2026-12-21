# gemini-api-cli（第三方技能，备份用）

> **声明：这不是本仓作者的作品。** 原仓库 **google-gemini/gemini-api-cli**（Google 官方，genai-sdk-team），Apache-2.0 许可证，原仓：https://github.com/google-gemini/gemini-api-cli
> 这里仅作个人备份自用（Muse 重置后恢复），不出售、不冒充原创。更新请优先去原仓拉最新版。

Google 官方 `gemini-api` CLI：给 AI agent 增加 Gemini 模型与托管代理能力——文本生成、生图、视频/配音/音乐、读 PDF/文件分析、录音转字幕、后台多步骤研究。一条命令 `gemini-api install-skill` 可装入 Claude Code / Codex / Cursor / Antigravity 等。

## 本目录内容

- `SKILL.md` — Muse 自定义技能说明（含审计结论与安全注入方式）
- `run.sh` — 调用入口，转调 custom.gemini 连接器 wrapper 注入 surrogate 凭据，不存任何真实 key

二进制本体不在本仓（约 19MB）：从原仓 GitHub Releases 下载官方发布版（当前用 v0.5.1，安装脚本会校验 checksum），放到 `~/workspace/tools/gemini-api/gemini-api`。

## 恢复安装（Muse 重置后）

```bash
# 1. 从原仓装二进制（推荐最新版）
#    https://github.com/google-gemini/gemini-api-cli/releases
# 2. 恢复技能封装
cp -r third-party/gemini-api-cli ~/workspace/custom-skills/gemini-api-cli
chmod +x ~/workspace/custom-skills/gemini-api-cli/run.sh
# 3. 需要 custom.gemini 连接器提供 key（surrogate 注入），不要把真实 key 写进任何文件
~/workspace/custom-skills/gemini-api-cli/run.sh generate --model gemini-3.5-flash-lite "OK"
```

## 审计记录（2026-12-21）

- 官方组织仓库，Apache-2.0，Go 单二进制，依赖均为主流库（cobra、charmbracelet、zalando/go-keyring 等）。
- 网络只连 `generativelanguage.googleapis.com`、`upload.googleapis.com` 等 Google API 域名；无遥测/统计上报代码。
- key 经 `GEMINI_API_KEY` 环境变量或系统钥匙串读取（回退 `~/.config/gemini-api/config.yaml`）；`--dry-run` 不发请求且凭据打码。本技能不用上游 `auth login` 落盘存 key，统一走连接器 surrogate 注入。
- shell 执行仅在 managed-agent 本地环境沙箱功能内（envruntime）。
- 免费档注意：默认模型及生图/视频/音乐可能要求付费档；日常文本用 flash-lite 模型。
