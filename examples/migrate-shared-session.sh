#!/bin/bash
# ============================================================
# 把多个 QQ 通道（官方机器人 / 普通号私聊 / 群聊）的会话指向
# 合并到「当前会话」，实现所有入口共用一个会话。
#
# 用法（在目标会话里跑）：
#   bash migrate.sh          # 合并到当前会话（读完重启引擎生效）
#   bash migrate.sh --dry    # 只打印将要改什么，不动文件
#
# 原理：DSH 的通道插件把「消息落到哪个会话」记在 json 配置里。
# 把各通道的 sessionId 统一改成当前会话 id，就等于所有入口共享上下文。
# 注意：改完要重启引擎才生效；改前会自动备份配置。
# ============================================================
set -uo pipefail

# ---- 按你的环境改这四行 ----
PREF=/root/.dsh-qqbot/model-prefs.json              # 官方号通道配置
AURA=/root/.dsh/plugins-data/aurabot/sessions.json  # 普通号/群通道配置
C2C_KEY="qqbot:你的官方号QQ:c2c:你的openid"          # model-prefs 里的键
AURA_KEYS="private:你的QQ号 group:你的群号"          # aurabot 里要合并的聊天
# --------------------------

DRY=0
[ "${1:-}" = "--dry" ] && DRY=1

NEW_SID="${DSH_SESSION_ID:-}"
[ -z "$NEW_SID" ] && { echo "❌ 拿不到当前会话 id（DSH_SESSION_ID 为空）"; exit 1; }

echo "===== 合并到会话：$NEW_SID ====="
echo "  官方号键：$C2C_KEY"
echo "  QQ号/群键：$AURA_KEYS"

if [ "$DRY" = "1" ]; then
  echo "  [dry] 只预览，不动文件"
  exit 0
fi

STAMP=$(date +%Y%m%d-%H%M%S)
cp "$PREF" "$PREF.bak-$STAMP" 2>/dev/null || true
cp "$AURA" "$AURA.bak-$STAMP" 2>/dev/null || true

python3 - "$NEW_SID" <<'PY'
import json, sys
new = sys.argv[1]
pref = '/root/.dsh-qqbot/model-prefs.json'
aura = '/root/.dsh/plugins-data/aurabot/sessions.json'
key = "qqbot:你的官方号QQ:c2c:你的openid"
aura_keys = ("private:你的QQ号", "group:你的群号")

d = json.load(open(pref))
d.setdefault('sessionIds', {})[key] = new
json.dump(d, open(pref, 'w'), ensure_ascii=False, indent=2)

d = json.load(open(aura))
for k in aura_keys:
    c = d['chats'].get(k)
    if c is None:
        continue
    c['sessionId'] = new
    if isinstance(c.get('sessions'), dict):
        for mode in c['sessions']:
            c['sessions'][mode] = new
json.dump(d, open(aura, 'w'), ensure_ascii=False, indent=2)
print("✅ 配置已改，重启引擎后生效")
PY
echo ""
echo "下一步：重启引擎，所有入口就会共用这一个会话。"
