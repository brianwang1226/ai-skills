# 跨平台热点调研

改编自开源项目 last30days-skill（作者 mvanhorn，MIT 协议）。原项目是斜杠命令加 Python 引擎，本技能保留它的研究逻辑，改用宿主 Agent 的免费工具跑，绝不花钱买 Key。原项目：https://github.com/mvanhorn/last30days-skill

## 解析话题

- 先把话题拆成可查的实体再动手查。

- 找出官方名称、英文名、相关账号、代码仓库、股票代码、子话题和常见同义词。

- 中文话题先确认有没有同名异物，比如"苹果"既是水果也是科技公司，查的时候要把无关结果滤掉。

- 话题含糊时先定一个可验证的版本再查，不要边查边换定义。

## 并行查免费来源

- 用宿主的网页搜索工具查新闻和网页，每次换不同角度查两到三轮，直到新结果不再改变结论。

- 用宿主的社交搜索工具查 Threads、Instagram 和 Facebook 的帖子，取点赞数、评论数、作者和原文链接，同一账号不要重复算。

- 用 shell 加 curl 和 jq 直接调公开 JSON 接口，每条命令加 `--max-time 15`，接口如下。

- Hacker News 用 `https://hn.algolia.com/api/v1/search?query=<关键词>&tags=story&hitsPerPage=5`，取标题、分数、评论数和链接。

- GitHub 用 `https://api.github.com/search/repositories?q=<关键词>&per_page=5`，取仓库全名、星数和简介，注意同名项目可能是完全不同的东西。

- Polymarket 用 `https://gamma-api.polymarket.com/markets?search=<关键词>&limit=5`，取问题和交易量，没有相关市场就写没有，不要硬凑。

- arXiv 用 `http://export.arxiv.org/api/query?search_query=all:<关键词>&max_results=3`，取标题，没有论文就写没有。

- Bluesky 用 `https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=<关键词>&limit=5`；该接口在某些网络环境下会返回 403，失败时写明失败原因，不要编造结果。

- YouTube 先用网页搜索找相关视频，拿到视频链接后再用 yt-dlp 拉字幕或简介核对内容，没有相关视频就写没有。

- Reddit 没有免费公开接口时用网页搜索加 reddit 关键词查，不要编造帖子数据。

- 每个来源单独记一条证据，写清查到的数字、时间和原文链接，查不到也记一条空结果。

## 查需要 Key 的来源

- 以下来源没有 Key 就跑不全，缺 Key 时走替代路线并在报告里写明缺了什么。

- X 需要 `X_BEARER_TOKEN` 或浏览器 Cookie，走网页搜索加 site:x.com 和社交搜索替代，只能看到公开帖子，拿不到完整时间线。

- TikTok、Instagram、Threads、Pinterest、LinkedIn 的评论和完整数据需要 ScrapeCreators 的 Key，前 10,000 次调用免费，之后按量付费，免费路线只用社交搜索和网页搜索看公开帖。

- 小红书没有公开接口，用网页搜索加小红书关键词替代，只能看到被搜索引擎收录的内容。

- Perplexity 或 OpenRouter 的深度研究要付费 Key，不用，改用网页搜索多轮查。

- Brave Search 每月 2,000 次免费查询，有 Key 可以用，没有就用宿主的网页搜索。

- Truth Social 需要 `TRUTHSOCIAL_TOKEN`，Telegram 需要 ScrapeCreators 的 Key 加频道列表，两者缺 Key 时直接跳过并写明。

- 绝不为了一次调研买 Key、买会员、买额度或订阅任何服务。

## 合并去重并打分

- 同一个故事出现在多个来源时合成一条，按来源数量和互动量排前面。

- 排序看真实互动、相关度和新鲜度三项，不要按搜索引擎排名照抄。

- 每个数字后面跟来源，链接用工具返回的原链接逐字复制，不要自己拼 URL。

- 不同来源数字打架时并列写出并说明差异，不要只挑顺眼的那个。

- 某个来源查不到结果时在报告里写查不到，不要用别的来源的数据冒充它。

- 报告里不写没有来源支撑的结论，推测要标明是推测。

## 写出带来源的报告

- 报告用中文写，分结论、证据、来源清单三部分。

- 结论先给一句话定性，再列三到五条关键事实，每条事实带来源。

- 证据按平台分小节，每节写查到了什么、互动量多少、原文链接是什么。

- 来源清单列出每个来源的查法、查到的条数和状态，空结果也列出来。

- 末尾写清楚本次调研的局限，比如哪些平台没查到、哪些数据是第三方转述。

- 涉及价格和订阅费时写清币种和出处，并提醒价格会变，以官方页面为准。

## 来源可用性

- 免 Key 可用的是新闻网页搜索、Threads 与 Instagram 与 Facebook 公开帖、Hacker News、GitHub 公开仓库搜索、Polymarket 公开市场、arXiv、YouTube 公开视频加 yt-dlp 字幕。

- 免 Key 部分可用的是 X 公开帖、Reddit 公开帖、小红书被收录内容，只能看到公开部分，拿不到完整时间线和评论。

- 需要 Key 的是 X 完整时间线、TikTok 与 Instagram 与 Threads 与 Pinterest 与 LinkedIn 的完整数据和评论、Perplexity 深度研究、Truth Social、Telegram 频道。

- Bluesky 公开接口免费，但某些网络环境下会返回 403，失败时如实记录。

## Alternatives for better results

- 话题刚发生不到一天时视频平台通常还没有内容，先以新闻加社交帖为准，第二天再补视频。

- 中文话题在英文平台基本没有讨论时不要硬凑英文来源，写明该平台无相关内容。

- 邀请码、价格、名额这类快速过期的信息要写清查询时间，超过几小时就可能失效。

- 同一话题反复调研时先读上一次的报告文件，只补新增证据，不要从头重查一遍。

## 安装与验证 (Install & verify)

依赖：宿主的网页搜索与社交搜索工具；shell 里的 `curl` 与 `jq`；可选 `yt-dlp`（查 YouTube 字幕时用，`pip install yt-dlp`）。不需要任何付费 Key。

冒烟测试：

```bash
curl -s --max-time 15 "https://hn.algolia.com/api/v1/search?query=agent&tags=story&hitsPerPage=3" | jq '.hits[] | {title, points, num_comments}'
```

预期：返回 3 条带标题、分数、评论数的 JSON。再对一个小话题跑一轮完整流程（解析实体 → 至少查 3 个免费来源 → 合并打分 → 写出带来源的报告），报告里每个数字都有来源链接、空结果也如实列出，即技能就绪。
