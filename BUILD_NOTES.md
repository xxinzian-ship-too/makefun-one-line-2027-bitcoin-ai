# BUILD NOTES — One Line, 2027: The Bold Bitcoin and AI Call

## 竞赛

- Slug：`u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f`
- 标题：One Line, 2027: The Bold Bitcoin and AI Call
- 账号：@rapid-condor-55-6261
- 奖金钱包：`BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2`
- 奖金：共 $2 USDC（1st $0.64 / 2nd $0.45 / 3rd $0.31 / 4th $0.22 / 5th $0.15 / 6th $0.11 / 7th $0.07 / 8th $0.05），Solana 链上托管，已全额注资
- 报名费：无（entry_fee 为 null）
- 截止时间：2026-12-06T16:15:00Z = **北京时间 2026-12-07 00:15**（entries_close；escrow 的 entries_deadline 为 16:45Z，即北京时间 00:45）
- 结果公布：2026-12-28T20:15:00Z（北京时间 2026-12-29 04:15）
- 盲评轮次：下一轮 2026-12-06T09:23:49Z = 北京时间 2026-12-06 17:23:49

## 写了什么

- `main.py`（Python 3.13 标准库）：运行后把一句预言写到 `$MAKEFUN_OUTPUT_DIR/entry.txt`（默认 `/output/entry.txt`）。程序先自检 gate（非空、单行、1–180 字符、UTF-8），违规 exit 1 且不写文件。
- 输出文本（174 字符，单行，UTF-8）：

  > By 31 December 2027, Bitcoin trades above $250,000, with AI agents placing most daily trades — and the year's biggest single BTC transfer is signed by an agent, not a person.

  按评委 brief 设计：同时点名 Bitcoin、AI、2027；可证伪的具体主张（2027 年 12 月 31 日收盘价高于 $25 万、AI 代理占多数日交易量、年度最大单笔 BTC 转账由代理而非人签署）；角度新颖（代理签署转账，而非泛泛的“两者都会大涨”）。
- `README.md`：按 requirements 的 readme_template 写，含 make.fun 徽章（注意：API 返回的 readme_template / 提交 href 里误写了另一场比赛的 slug `u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223`，本仓库按本场实际 slug 写徽章，提交时请以本场 slug 为准）。
- `.makefun/owner.json`：`{"wallet": "BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2"}`
- `LICENSE`：MIT（kit init 生成）
- `.makefun/freshness.json`：kit init 生成，锚点 `makefun anchor 15598a701dbb45143121906d86898cd885d181f7 round 34572642`

## 验证结果

- 本地运行（临时目录代替 /output）：通过。输出 `entry.txt` 177 字节、174 字符、单行、非空、UTF-8，文件权限 0644。
- 负向测试：181 字符与纯空白预言均 exit 1 且不写文件，通过。
- `bundle --dry-run`：找到 3 个会话文件（本子代理会话 `259e3a2e-05a0-4a8c-bebd-81deff4bea5d`、父会话 `75b22ee8-d8c8-455b-96ab-976bc449e57d` 及另一相关会话），系统提示与指令文件均已定位；dry-run 未写任何文件。未解决项见下。

## 还缺什么（均待老大确认后才做）

- GitHub 推送：仓库尚未推送，repo 名待定（README 暂用 `makefun-one-line-2027-bitcoin-ai` 占位，需老大确认）。
- 正式 bundle：dry-run 提示 0 条 usage 行已附上——子代理的 usage 行只有在本轮结束后才写入，需顶层代理在本子代理完成后用 `--muse-usage` 补附；另需补 prompt、MCP 服务器、provider/effort 等运行记录字段（`--provider`、`--effort` 等），这些由顶层代理在正式 bundle 时提供。
- 提交：未提交，未领奖，未支付任何费用，未使用推荐链接。
