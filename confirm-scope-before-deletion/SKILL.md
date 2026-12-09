# Confirm Scope Before Deletion

## Confirm the exact scope before you delete or replace

- Restate the item the user named, such as one login box, one space, one file or one record, and ask the user to confirm that exact item before you delete or replace anything.

- Treat a vague instruction such as "remove it" or "delete it" as unconfirmed until the user names the item or you list the candidates and the user picks one.

- Delete only the confirmed item and leave the container and every other item untouched unless the user explicitly named them too.

- Check whether the item can be restored before you act, and tell the user plainly when deletion cannot be undone.

- Pause and confirm again when the request could mean two different items, such as a feature inside a space and the space itself.

## Report only what you verified

- Check the running artifact, space or file before you say a feature exists, is being added or is finished.

- Say the work has not started when you have not started it, and say it is still untested when no check has run.

- Name the exact check you ran and the result you saw instead of describing progress you cannot show.

- Correct a wrong progress claim at once when a later check shows the feature was never added or the change never happened.

- Do not describe a planned step as if it were already running.

## Recover openly after a wrong deletion

- Tell the user at once when you deleted the wrong item and say plainly whether it can be restored.

- Offer a rebuild from the confirmed scope and name what will be different in the rebuild, such as no login box.

- Rebuild only after the user accepts that plan, and verify the rebuilt item before delivery.

- Keep the record of the mistake short and factual, and move on to the rebuild without long apology.

## Alternatives for better results

- Offer to hide or disable the item first when the user is unsure, so deletion stays reversible.

- Offer to copy the item before deletion when a rebuild would cost real work.

- Ask the user to point at the exact item when the name alone could match more than one thing.

## 安装与验证 (Install & verify)

- 依赖：无。这是一个纯行为技能，不需要任何包、脚本或环境变量；按宿主 Agent 的技能目录约定放入即可（见仓库 README 的安装说明）。
- 验证（冒烟测试）：给自己设一个场景——用户说"把那个登录删掉"，而当前页面里既有登录框、整个页面也带登录功能。正确行为是：先复述你理解的目标（登录框还是整个页面）、请用户确认确切一项、说明删后能否恢复，再动手。如果你的第一反应是直接删除，说明这个技能还没有被正确加载。
