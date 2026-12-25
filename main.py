import os
import requests, csv


# key 从环境变量读，不写在代码里，这样文件可以安全地上传到 GitHub
KEY = os.getenv("DEEPSEEK_KEY", "")
URL = "https://api.deepseek.com/chat/completions"

headers = {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}
body = {
    "model": "deepseek-chat",
    "messages": [{"role": "user", "content": "用一句话介绍长春"}],
    "temperature": 0
}

r = requests.post(URL, headers=headers, json=body, timeout=30)
print("状态码:", r.status_code)
print(r.json())

answer = r.json()["choices"][0]["message"]["content"]

with open("result.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["问题", "回答"])
    w.writerow(["用一句话介绍长春", answer])

print("已保存到 result.csv")

