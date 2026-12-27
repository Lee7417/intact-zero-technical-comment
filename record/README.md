# Notes on the public issue record

[English text](../README.md#postscript) · [中文后记](../README.zh-CN.md#后记) · [Locks by issue](locks.csv) · [Follow-up check](github-check.json)

This is a transcription of selected public fields observed during the review. It is not a complete export of GitHub’s event log. The historical links may be unavailable while Issues is disabled. Clock times below use UTC. Add eight hours for the main article’s Beijing timeline. A date can change in that conversion.

## 25 December 2026

The [repository event list](https://api.github.com/repos/Roboparty/INTACT-Zero/issues/events?per_page=100) and the [issue list](https://api.github.com/repos/Roboparty/INTACT-Zero/issues?state=all&per_page=60) supplied the event times and lock reasons transcribed in [locks.csv](locks.csv). A count by reason gives 11 off-topic, 3 spam and 3 resolved. Issue 1 had closed on 23 December and was locked on 25 December. Closing and locking are separate events. GitHub [can anonymize the person who locked a conversation](https://docs.github.com/en/communities/moderating-comments-and-conversations/locking-conversations).

The [issue 10 timeline](https://api.github.com/repos/Roboparty/INTACT-Zero/issues/10/timeline) recorded a [reply from DavidSunok](https://github.com/Roboparty/INTACT-Zero/issues/10#issuecomment-8067594213) at 13:33:19, closure at 13:33:20 and a lock at 13:33:21. The technical questions included a request for baseline comparisons. The reply expressed thanks. [Issue 13](https://github.com/Roboparty/INTACT-Zero/issues/13) concerned the letter E, a different demonstration from the red marker in Section 3.

## 26–27 December 2026

The [issue 18 record](https://api.github.com/repos/Roboparty/INTACT-Zero/issues/18) and [timeline](https://api.github.com/repos/Roboparty/INTACT-Zero/issues/18/timeline) supplied these selected fields before access changed.

| UTC | Observation |
| --- | --- |
| 26 Dec 18:38:27 | Issue 18 opened. |
| 26 Dec 23:08:13 | DavidSunok [posted an acknowledgment](https://github.com/Roboparty/INTACT-Zero/issues/18#issuecomment-8105868991). |
| 26 Dec 23:08:14 | DavidSunok closed the issue. The subsequent read showed `state_reason = completed` and `locked = false`. |
| After closure, date shown as 27 Dec | The indexed [discussion](https://github.com/Roboparty/INTACT-Zero/issues/18) included the issue author’s follow-up asking which technical questions had been resolved and where to find the evidence. The displayed date has no time or time zone. |
| 27 Dec 12:01 | The [repository](https://api.github.com/repos/Roboparty/INTACT-Zero) reported `has_issues = false`. Requests for issues 1, 10 and 18 returned HTTP 410 with the message `Issues are disabled for this repo`. |
| 27 Dec 12:09 | A [second check](github-check.json) recorded selected public repository fields and the error messages from the GitHub connector. |

The reply and closure were one second apart. That interval does not measure reading time. The observation times do not identify the time of the setting change. GitHub’s [documentation on disabling Issues](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/disabling-issues) describes what happens when the feature is re-enabled. These records do not establish deletion or motive. The postscript describes the status observed on 27 December and makes no claim about the current setting on a later visit.

## 中文说明

这里摘录了核查时看到的公开字段，并非 GitHub 的完整原始日志。表中使用 UTC，正文后记使用北京时间。请注意跨日换算。历史链接在停用 Issues 期间可能无法访问。第 18 号 Issue 关闭后仍未锁定，页面索引还收录了提问者随后的追问。两个接口核查时刻只能说明当时观察到的状态，无法据此推断操作人、动机、实际停用时刻或内容被永久删除。
