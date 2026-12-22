# ai-skills

Sato's personal collection of AI skill packages. Each skill lives in its own folder with a `SKILL.md` and a `skill.yaml`, ready to drop into a new AI's custom-skills directory.

个人沉淀的 AI 技能包合集。每个技能一个文件夹，含 `SKILL.md` 和 `skill.yaml`，新建 AI 时直接拿去装。

## Skills

| Skill | What it does |
|---|---|
| [ai-refusal-diagnosis](ai-refusal-diagnosis/) | Diagnose AI safety refusals, detect over-refusal and false-positive filtering, improve legitimate requests, and provide safe alternatives. 诊断模型误判导致的安全拒绝，给出改进问法和安全替代方案。 |
| [confirm-scope-before-deletion](confirm-scope-before-deletion/) | Confirm the exact item and scope with the user before any irreversible deletion or replacement, and report only progress you have verified. 删除或替换前先跟用户确认确切对象，只汇报核实过的进度。 |
| [douyin-video-extraction](douyin-video-extraction/) | Download or analyze a Douyin video from its share link without login by capturing the detail response with a stealth browser. 免登录抓抖音视频数据。带 `scripts/`，依赖与运行方法见它自己的 SKILL.md 安装一节。 |
| [last30days](last30days/) | Research a topic across news, social platforms and public APIs in parallel, then merge, dedupe and rank findings by real engagement into a sourced report. 跨平台热点调研，写带来源的报告。 |
| [local-computer-delivery](local-computer-delivery/) | Deliver files, programs or extensions to the user's own computer via a hosted link or exact steps they run themselves, never by promising a direct write to their desktop. 文件发到用户自己电脑：给托管链接或让用户自己跑的步骤，绝不承诺直接写桌面。 |
| [scrapling](scrapling/) | Scrape public web pages into structured data with Scrapling — static Fetcher first, stealth browser for JS-rendered or lightly protected pages. 网页结构化抓取。 |
| [second-model-sidecar](second-model-sidecar/) | Delegate suitable subtasks to a second, faster or cheaper model and cross-verify its output before using it. 第二模型外置大脑：委托、标注来源、交叉核对。 |
| [x-post-fetch](x-post-fetch/) | Read an X (Twitter) post's full text, author thread, replies, quotes and articles over plain HTTPS without a browser or login. 免登录读 X 帖子全文和整串。带 `scripts/`，依赖与运行方法见它自己的 SKILL.md 安装一节。 |

## Install（给别的 AI 安装）

Copy the skill folders into that AI's custom-skills directory. The layout is the same for every skill — a folder named after the skill, with `SKILL.md` and `skill.yaml` inside; the two script skills also carry a `scripts/` folder:

```
custom-skills/
├── ai-refusal-diagnosis/
│   ├── SKILL.md
│   └── skill.yaml
├── confirm-scope-before-deletion/
│   ├── SKILL.md
│   └── skill.yaml
├── douyin-video-extraction/
│   ├── SKILL.md
│   ├── skill.yaml
│   └── scripts/
│       ├── stealth_cap.py
│       └── chain_proxy.py
├── last30days/
│   ├── SKILL.md
│   └── skill.yaml
├── local-computer-delivery/
│   ├── SKILL.md
│   └── skill.yaml
├── scrapling/
│   ├── SKILL.md
│   └── skill.yaml
├── second-model-sidecar/
│   ├── SKILL.md
│   └── skill.yaml
└── x-post-fetch/
    ├── SKILL.md
    ├── skill.yaml
    └── scripts/
        └── x_thread.py
```

Then ask it to search its skills for the skill name to verify it is installed.

Skills with a `scripts/` folder (douyin-video-extraction, x-post-fetch) need their scripts copied along, and their dependencies installed as described in their own SKILL.md "Install & verify" section. Scripts are copied as-is and never run during installation.

## Third-party backups（第三方备份，非原创，不出售）

Backups of third-party skills Brian uses, kept here so they can be restored
after a Muse reset. Each folder keeps its upstream author attribution,
license, and restore steps. Not original work of this repo, not for sale.

| Skill | Upstream | License |
|---|---|---|
| [muse-xkit](third-party/muse-xkit/) | Jonnyhlkw/muse-xkit | MIT |
| [rea-video](third-party/rea-video/) | JuneYaooo/rea-video | Apache-2.0 |
| [ai-video-replica](third-party/ai-video-replica/) | hiwise/qm-muse-skill | MIT |
| [gemini-api-cli](third-party/gemini-api-cli/) | google-gemini/gemini-api-cli（Google 官方） | Apache-2.0 |
| [lightpanda](third-party/lightpanda/) | lightpanda-io/browser | AGPL-3.0 |
