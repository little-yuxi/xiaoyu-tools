#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
崩坏：星穹铁道 米游社每日签到脚本
- 从云崽数据库读取已绑定的 cookie
- 调用米游社签到 API（luna/sign，带 DS 签名）
- 输出简洁结果供小鱼转发
"""
import os
import sqlite3
import json
import time
import hashlib
import random
import string
import urllib.request

ACT_ID = "e202304121516551"  # 星穹铁道 act_id
UID = os.environ.get("MHY_UID", "")  # 填你的 UID
REGION = "prod_gf_cn"        # 国服 region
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

def gen_ds(body_str="", query=""):
    salt = "".join(random.choices(string.ascii_letters + string.digits, k=6))
    t = int(time.time())
    r = "".join(random.choices(string.digits, k=6))
    s = f"salt={salt}&t={t}&r={r}&b={body_str}&q={query}"
    m = hashlib.md5(s.encode()).hexdigest()
    return f"{t},{r},{m}"

def sign():
    ck = get_cookie()
    body = json.dumps({"act_id": ACT_ID, "region": REGION, "uid": UID})
    headers = {
        "Cookie": ck,
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Linux; Android 13; M2012K11AC) AppleWebKit/537.36 miHoYoBBS/2.56.1",
        "x-rpc-act_id": ACT_ID,
        "x-rpc-client_type": "2",
        "x-rpc-app_version": "2.56.1",
        "x-rpc-channel": "miyousheluodi",
        "x-rpc-platform": "android",
        "x-rpc-device_id": "0b0a1b2c-3d4e-5f6a-7b8c-9d0e1f2a3b4c",
        "x-rpc-device_name": "Xiaomi 12",
        "x-rpc-device_model": "M2012K11AC",
        "x-rpc-sys_version": "13",
        "DS": gen_ds(body),
        "Origin": "https://webstatic.mihoyo.com",
        "Referer": "https://webstatic.mihoyo.com/",
    }
    req = urllib.request.Request(
        "https://api-takumi.mihoyo.com/event/luna/sign",
        data=body.encode(), headers=headers)
    try:
        resp = urllib.request.urlopen(req, timeout=20)
        data = json.loads(resp.read().decode())
    except Exception as e:
        return f"签到请求失败：{e}"

    retcode = data.get("retcode")
    d = data.get("data") or {}
    success = d.get("success")

    if retcode == 0 and success == 1:
        return "崩铁签到成功 ✅"
    if retcode == 0 and success == 0:
        return "崩铁今日已签到（重复）"
    if retcode in (-5003,):
        return "崩铁今日已签到（重复）"
    if retcode == -100 or retcode == 10001 or retcode == 10103:
        return "崩铁签到失败：Cookie 已失效，需要主人重新绑定"
    return f"崩铁签到失败：{data.get('message') or retcode}"

if __name__ == "__main__":
    print(sign())
