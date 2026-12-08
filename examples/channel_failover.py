#!/usr/bin/env python3
"""多通道统一接入 + 兜底路由示例。

纯标准库，不依赖任何具体协议端。思路：
- 每条消息带 channel/target/msg_id 元数据
- 发送时选第一个健康通道，失败按 fallback 顺序重试
- 重试用 msg_id 去重，避免同一条发两遍
"""
from dataclasses import dataclass, field
from typing import Callable, Iterable


@dataclass
class Channel:
    name: str
    healthy: bool = True
    send_fn: Callable[[str, str], bool] = field(default=lambda target, text: True)

    def send(self, target: str, text: str) -> bool:
        if not self.healthy:
            return False
        try:
            return bool(self.send_fn(target, text))
        except Exception:
            self.healthy = False
            return False


class Router:
    def __init__(self, channels: Iterable[Channel], fallback: list[str]):
        self.channels = {c.name: c for c in channels}
        self.fallback = fallback
        self.sent_ids: set[str] = set()

    def pick(self) -> list[Channel]:
        """按 fallback 顺序返回健康通道。"""
        return [self.channels[n] for n in self.fallback if n in self.channels and self.channels[n].healthy]

    def send(self, target: str, text: str, msg_id: str | None = None) -> bool:
        if msg_id and msg_id in self.sent_ids:
            return True  # 幂等去重
        for ch in self.pick():
            if ch.send(target, text):
                if msg_id:
                    self.sent_ids.add(msg_id)
                print(f"[{ch.name}] 发送成功 -> {target}")
                return True
            print(f"[{ch.name}] 发送失败，切下一个通道")
        print("所有通道都不可用，消息暂存待补发")
        return False


if __name__ == "__main__":
    channels = [
        Channel("qqbot", healthy=True),
        Channel("qq", healthy=False),
        Channel("wechat", healthy=True),
    ]
    router = Router(channels, fallback=["qqbot", "qq", "wechat"])
    router.send("c2c:123", "在的～", msg_id="m-001")
    router.send("c2c:123", "在的～", msg_id="m-001")  # 重复，幂等跳过
