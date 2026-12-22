# Lightpanda（第三方备份声明）

> **声明：本目录内容不是 Brian 本人作品。** 这是第三方开源工具 Lightpanda 的个人备份与调用说明，仅用于 Muse 重置后恢复环境，**不对外销售**。

- 上游仓库：https://github.com/lightpanda-io/browser
- 作者/组织：lightpanda-io
- 许可证：AGPL-3.0
- 用途：Zig 开发的无头浏览器，专为 AI Agent 批量抓取公开网页设计，省内存、速度快。

## 本地安装记录（2026-12-22）

- 版本：官方 release v1.0.10（2026-12-18 发布），`lightpanda-x86_64-linux`
- 位置：`~/workspace/tools/lightpanda/lightpanda`（75MB，二进制不进本仓库）
- sha256：`72b2d02b9deddbd168e9aef5ee57636fd016585413d26f6d5846d48944343e82`
- 审计：官方仓库 43.6k stars、2023-02 创建、持续活跃；只下载官方 release 二进制，未运行第三方脚本；无账号/key。
- 实测：`fetch --dump markdown` 抓 example.com 与 news.ycombinator.com 正文完整，单页约 6–7 秒（含默认 5 秒等待）。

## 恢复步骤

```bash
mkdir -p ~/workspace/tools/lightpanda
curl -L -o ~/workspace/tools/lightpanda/lightpanda \
  https://github.com/lightpanda-io/browser/releases/download/1.0.10/lightpanda-x86_64-linux
chmod +x ~/workspace/tools/lightpanda/lightpanda
~/workspace/tools/lightpanda/lightpanda version
```

技能说明见同目录 `SKILL.md`，恢复时复制到 `~/workspace/custom-skills/lightpanda/SKILL.md`。
