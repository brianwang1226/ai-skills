# ai-skills

Sato's personal collection of AI skill packages. Each skill lives in its own folder with a `SKILL.md` and a `skill.yaml`, ready to drop into a new AI's custom-skills directory.

个人沉淀的 AI 技能包合集。每个技能一个文件夹，含 `SKILL.md` 和 `skill.yaml`，新建 AI 时直接拿去装。

## Skills

| Skill | What it does |
|---|---|
| [ai-refusal-diagnosis](ai-refusal-diagnosis/) | Diagnose AI safety refusals, detect over-refusal and false-positive filtering, improve legitimate requests, and provide safe alternatives. 诊断模型误判导致的安全拒绝，给出改进问法和安全替代方案。 |

## Install（给别的 AI 安装）

Copy the skill folder into that AI's custom-skills directory, e.g.:

```
custom-skills/ai-refusal-diagnosis/SKILL.md
custom-skills/ai-refusal-diagnosis/skill.yaml
```

Then ask it to search its skills for the skill name to verify it is installed.
