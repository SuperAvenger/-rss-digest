#!/usr/bin/env python3
"""
测试飞书 Webhook 是否有效（安全版：仅从环境变量读取，默认 dry-run）
用法：
  FEISHU_WEBHOOK="https://open.feishu.cn/open-apis/bot/v2/hook/<your-token>" python test_webhook.py --send
"""

import argparse
import os
import sys
from datetime import datetime
from urllib.parse import urlparse

import requests


def build_payload() -> dict:
    today = datetime.now().strftime("%Y-%m-%d")
    message = (
        "🧪 **Webhook 测试消息**\n\n"
        "这是一条手动触发的连通性测试消息。\n\n"
        f"时间：{today}"
    )
    return {
        "msg_type": "interactive",
        "card": {
            "header": {
                "title": {"tag": "plain_text", "content": "🧪 Webhook 测试"},
                "template": "blue",
            },
            "elements": [{"tag": "markdown", "content": message}],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Feishu webhook from FEISHU_WEBHOOK env var.")
    parser.add_argument(
        "--send",
        action="store_true",
        help="Actually send the test card to Feishu (default is dry-run).",
    )
    args = parser.parse_args()

    webhook = os.environ.get("FEISHU_WEBHOOK", "").strip()
    if not webhook:
        print("❌ 未设置 FEISHU_WEBHOOK 环境变量，已中止。严禁在源码中硬编码 Webhook。", file=sys.stderr)
        return 1

    parsed = urlparse(webhook)
    if parsed.scheme != "https" or not parsed.netloc:
        print("❌ FEISHU_WEBHOOK 格式无效，必须为 HTTPS URL。", file=sys.stderr)
        return 1

    payload = build_payload()
    if not args.send:
        print(f"ℹ️ Dry-run 模式（目标主机：{parsed.netloc}）。如需真实发送请显式传入 --send。")
        return 0

    try:
        response = requests.post(webhook, json=payload, timeout=30)
        print(f"响应状态码：{response.status_code}")
        response.raise_for_status()
        result = response.json()
        code = result.get("code", result.get("StatusCode"))
        if code in (0, "0"):
            print("✅ 测试成功！飞书推送正常工作")
            return 0
        print(f"⚠️ 飞书返回业务错误码：{code}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"❌ 请求异常：{type(exc).__name__}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
