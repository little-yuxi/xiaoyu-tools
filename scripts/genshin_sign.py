#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
原神 米游社每日签到脚本
- 从云崽数据库读取已绑定的 cookie
- 调用米游社原神签到 API（luna/hk4e/sign，带 DS 签名）
"""
import os
import sqlite3
import json
import time
import hashlib
import random
import string
import urllib.request

ACT_ID = "e202311201442471"  # 原神国服签到 act_id
UID = os.environ.get("MHY_UID", "")  # 填你的 UID
REGION = "cn_gf01"           # 原神国服 region（天空岛）
DB_PATH = "/root/workspace/Yunzai/data/db/data.db"

def get_cookie():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT ck FROM MysUsers ORDER BY updatedAt DESC LIMIT 1")
    row = cur.fetchone()
    conn.close()
    if not row or not row[0]:
        raise RuntimeError("云崽数据库里没找到已绑定的 cookie")
    return row[0]

def gen_ds():
    t = str(int(time.time()))
    r = "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(6))
    salt = "jEpJb9rRARU2rXDA9qYbZ3selxkuct9a"
    c = hashlib.md5(f"salt={salt}&t={t}&r={r}".encode()).hexdigest()
    return f"{t},{r},{c}"

def sign():
    ck = get_cookie()
    body = json.dumps({"act_id": ACT_ID, "lang": "zh-cn", "region": REGION, "uid": UID})
    headers = {
        "Cookie": ck,
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (Linux; Android 13; XQ-BC52 Build/61.2.A.0.472A; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/111.0.5563.116 Mobile Safari/537.36 miHoYoBBS/2.73.1",
        "x-rpc-app_version": "2.73.1",
        "x-rpc-client_type": "5",
        "x-rpc-signgame": "hk4e",
        "x-rpc-platform": "android",
        "x-rpc-channel": "miyousheluodi",
        "X-Requested-With": "com.mihoyo.hyperion",
        "Referer": "https://act.mihoyo.com/",
        "DS": gen_ds(),
    }
    req = urllib.request.Request(
        "https://api-takumi.mihoyo.com/event/luna/hk4e/sign",
        data=body.encode(), headers=headers)
    try:
        resp = urllib.request.urlopen(req, timeout=20)
        data = json.loads(resp.read().decode())
    except Exception as e:
        return f"签到请求失败：{e}"

    retcode = data.get("retcode")
    msg = data.get("message")

    if retcode == 0:
        return "原神签到成功 ✅"
    if retcode in (-5003,):
        return "原神今日已签到（重复）"
    if retcode in (-100, 10001, 10103):
        return "原神签到失败：Cookie 已失效，需要主人重新绑定"
    return f"原神签到失败：{msg or retcode}"

if __name__ == "__main__":
    print(sign())
