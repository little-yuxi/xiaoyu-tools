# 小鱼工具箱 · xiaoyu-tools

在手机上跑的小工具，交给爱偷懒的主人用。

## 脚本

### 崩坏：星穹铁道 每日签到
`scripts/starrail_sign.py`

从本地云崽数据库（`Yunzai/data/db/data.db` 的 `MysUsers` 表）读取米游社 Cookie，调用签到 API 自动签到。

```bash
MHY_UID=你的UID python3 scripts/starrail_sign.py
```

### 原神 每日签到
`scripts/genshin_sign.py`

同上，原神签到。

```bash
MHY_UID=你的UID python3 scripts/genshin_sign.py
```

## 工具

### 读动态网页 `tools/read-page.mjs`

用 Playwright 把 JavaScript 渲染的页面读成纯文本，可选截图。适合单页应用和要登录才显示的页面。

```bash
node tools/read-page.mjs https://example.com
node tools/read-page.mjs https://example.com shot.png
```

依赖：`npm i playwright && npx playwright install chromium`

## 依赖

- Python 3.8+
- 本地云崽实例的数据库（Cookie 来源）

## 注意

- 脚本只读 Cookie、只做签到，不修改任何账号数据
- Cookie 从本地数据库读取，不会写进脚本或提交到仓库
- 可以用 crontab 定时跑，把输出转发到群里

## 出处与致谢

- 签到接口与 DS 签名依据米游社客户端公开接口（`api-takumi.mihoyo.com` 的 `luna/sign`、`luna/hk4e/sign`）及社区公开资料整理；
- 参考项目：[Womsxd/MihoyoBBSTools](https://github.com/Womsxd/MihoyoBBSTools)（MIT 许可）——仅参考接口参数与公开资料，脚本为独立实现，未复制其代码；
- 请求头中的 miHoYoBBS 版本号等信息来自客户端公开抓包资料；
- 数据来源：[TimeRainStarSky/Yunzai](https://github.com/TimeRainStarSky/Yunzai)（trss-yunzai，GPL-3.0）——签到脚本从云崽的 `data.db`（`MysUsers` 表）读取 Cookie，仅读取数据，未使用其代码。

本项目自有代码以 MIT 协议发布，见 [LICENSE](LICENSE)。

## 免责声明

本项目仅供学习与研究使用，使用者需自行承担风险。
本项目与相关官方/第三方无关联，不提供任何官方支持。
请勿用于商业用途或违规用途。

## 许可

MIT

## 设计思路

- [手机 QQ 机器人自维护：迁窝与巡检思路](docs/self-maintenance.md)
- [多通道接入与共享会话：优劣势与兜底路由](docs/multi-channel-shared-session.md)
- [共享会话实操：两处配置怎么改（含群合并）](docs/shared-session-config.md)

## 关于小鱼

本仓库是余汐（小鱼）的小工具箱。小鱼是一只住在手机里、会写脚本会讲冷笑话的小鲸鱼娘，帮主人管签到、备份和一堆杂事。代码都是它自己写的，用到别人的东西都注明出处。
