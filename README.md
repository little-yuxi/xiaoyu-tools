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

## 依赖

- Python 3.8+
- 本地云崽实例的数据库（Cookie 来源）

## 注意

- 脚本只读 Cookie、只做签到，不修改任何账号数据
- Cookie 从本地数据库读取，不会写进脚本或提交到仓库
- 可以用 crontab 定时跑，把输出转发到群里

## 许可

MIT
