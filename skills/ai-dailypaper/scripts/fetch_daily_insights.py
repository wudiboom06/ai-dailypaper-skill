# ============================================================
# 按日查询转群句子 - 只把密钥发送给固定的 HTTPS 服务
# ============================================================
import argparse
import http.client
import json
import os
from pathlib import Path
import ssl
import sys
from urllib.parse import urlencode


def main():
    parser = argparse.ArgumentParser(description="查询 AI 日报转群文案")
    parser.add_argument("--date", help="例如 20261208，默认北京时间今天")
    args = parser.parse_args()
    path = Path.home() / ".ai-dailypaper" / "token"
    token = path.read_text(encoding="utf-8-sig").strip() if path.is_file() else ""
    token = token or os.getenv("AI_DAILYPAPER_TOKEN", "").strip()
    if not token:
        sys.exit("请将星球文章中的只读 Token 保存到 ~/.ai-dailypaper/token 后再查。")
    if not all(33 <= ord(c) <= 126 for c in token):
        sys.exit("请检查密钥文件，只保留一行只读 Token。")

    # ========= 使用系统信任链，拒绝跟随重定向 =========
    target = "/api/open/daily-insights"
    if args.date is not None:
        target += "?" + urlencode({"date": args.date})
    context = ssl.create_default_context()
    # 部分 macOS Python 安装没有自带根证书，使用系统证书包。
    if sys.platform == "darwin" and not context.get_ca_certs() and Path("/etc/ssl/cert.pem").is_file():
        context.load_verify_locations(cafile="/etc/ssl/cert.pem")
    connection = http.client.HTTPSConnection("101.42.42.153", timeout=15, context=context)
    try:
        connection.request("GET", target, headers={"X-API-Key": token})
        response = connection.getresponse()
        if response.status != 200:
            sys.exit("查询失败，HTTP %d" % response.status)
        payload = json.loads(response.read().decode("utf-8"))
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    finally:
        connection.close()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, http.client.HTTPException):
        sys.exit("查询失败，请检查密钥文件、网络或 HTTPS 证书。")
