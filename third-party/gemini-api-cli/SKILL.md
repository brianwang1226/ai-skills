# Gemini API CLI（gemini-api）

Google 官方 `gemini-api` CLI（仓库 google-gemini/gemini-api-cli，Apache-2.0）的 Muse 技能封装。给 Muse 增加 Gemini 模型与托管代理能力：文本生成、生图、视频/配音/音乐、读 PDF/文件分析、录音转字幕、后台多步骤研究（managed agent）。

## 来源与归属

- 上游仓库：https://github.com/google-gemini/gemini-api-cli （Google 官方，genai-sdk-team）
- 本技能只是调用封装（SKILL.md + run.sh），非本人作品；二进制为上游官方发布版 v0.5.1，位于 `~/workspace/tools/gemini-api/gemini-api`。
- 审计记录（2026-12-21）：Go 单二进制；网络只连 `generativelanguage.googleapis.com` / `upload.googleapis.com` 等 Google API 域名；无遥测/统计上报；key 经 `GEMINI_API_KEY` 环境变量或系统钥匙串读取，`--dry-run` 输出自动打码；shell 执行仅在 managed-agent 本地环境沙箱功能内。安装脚本从 GitHub Releases 下载并校验 checksum。

## 怎么用

```bash
~/workspace/custom-skills/gemini-api-cli/run.sh <command> ...
# 例：文本生成（免费额度优先 flash-lite）
~/workspace/custom-skills/gemini-api-cli/run.sh generate --model gemini-3.5-flash-lite "your prompt"
# 例：生图（可能需要付费档，先 --dry-run）
~/workspace/custom-skills/gemini-api-cli/run.sh image "a robot mascot" --out ./assets/ --dry-run
```

- 命令一览：`generate` / `image` / `video` / `tts` / `music` / `analyze` / `transcribe` / `agent` / `models`，细节看 `run.sh --help` 或 `run.sh <command> --help`。
- 新命令先 `--dry-run` 预览（不发请求、不读钥匙串、凭据打码），确认后再真跑。

## 凭据（安全注入）

- 不在本技能里存任何 key。run.sh 转调 `~/workspace/custom-connectors/custom.gemini/bin/gemini-cli.sh`，它从 custom.gemini 连接器取 `hsurr:` surrogate 注入 `GEMINI_API_KEY` 环境变量，真实 key 由 Muse 在发往已注册域名 generativelanguage.googleapis.com 时替换，全程不明文落盘、不进日志。
- 禁止把真实 key 写进技能文件、仓库或命令参数；不要用上游的 `auth login` 把 key 存进本机钥匙串/配置文件。

## 额度与规则

- Brian 的 key 是 AI Studio 免费档：按模型按日限额。日常文本用 `gemini-3.5-flash-lite`；默认模型及生图/视频/音乐可能要求付费档，报 429/付费提示就如实报告，不要重试刷额度、不绑卡。
- Gemini 输出要标明是 Gemini 的，事实性内容核实后再转述。
- 不要把 Brian 的私人材料超出任务需要地发给 Gemini；他要求分析的文件可以。

## Available connectors

- [Gemini](~/workspace/custom-connectors/custom.gemini/CONNECTOR.md)
