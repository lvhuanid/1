import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

# 现在可以通过 os.getenv() 来读取密钥了
FEISHU_WEBHOOK_URL = os.getenv("FEISHU_WEBHOOK_URL")
def send_feishu_message(webhook_url, content):
    """向飞书群发送文本消息"""
    headers = {
        "Content-Type": "application/json"
    }
    payload = {
        "msg_type": "text",
        "content": {
            "text": content
        }
    }

    response = requests.post(webhook_url, headers=headers, data=json.dumps(payload))
    
    # 检查是否发送成功
    if response.status_code == 200:
        print("消息发送成功！")
    else:
        print(f"消息发送失败，状态码：{response.status_code}，返回信息：{response.text}")

if __name__ == "__main__":

    message = "你好，这是一条来自 Python 项目的测试消息!！"
    
    send_feishu_message(FEISHU_WEBHOOK_URL, message)