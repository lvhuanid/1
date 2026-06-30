import requests
import os
from dotenv import load_dotenv

# 本地开发时加载 .env 文件；GitHub Actions 中找不到文件则自动跳过
load_dotenv()

FEISHU_WEBHOOK_URL = os.getenv("FEISHU_WEBHOOK_URL")

def send_feishu_message(webhook_url, content):
    if not webhook_url:
        raise ValueError("❌ FEISHU_WEBHOOK_URL 环境变量未设置！")
    
    headers = {"Content-Type": "application/json"}
    payload = {
        "msg_type": "text",
        "content": {"text": content}
    }

    response = requests.post(webhook_url, headers=headers, json=payload)
    if response.status_code == 200:
        print("✅ 消息发送成功！")
    else:
        print(f"❌ 发送失败，状态码：{response.status_code}，返回：{response.text}")

if __name__ == "__main__":
    send_feishu_message(FEISHU_WEBHOOK_URL, "你好，这是一条综合配置的测试消息！")