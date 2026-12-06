#!/usr/bin/env python3
"""检查支付接入所需环境变量是否齐全。

Usage:
    python check_payment_env.py wechat .env
    python check_payment_env.py alipay .env
    python check_payment_env.py dual .env
    python check_payment_env.py miliu .env
"""

import sys
from pathlib import Path

BASE_KEYS = ["PAY_NOTIFY_URL", "PAY_RETURN_URL"]

PROVIDERS = {
    "wechat": [
        "WECHAT_APPID",
        "WECHAT_MCH_ID",
        "WECHAT_SERIAL_NO",
        "WECHAT_PRIVATE_KEY",
        "WECHAT_API_V3_KEY",
    ],
    "alipay": [
        "ALIPAY_APP_ID",
        "ALIPAY_PRIVATE_KEY",
        "ALIPAY_PUBLIC_KEY",
        "ALIPAY_GATEWAY",
    ],
    "miliu": [
        "MILIU_LIVE",
        "MILIU_PID",
        "MILIU_RSA_PRIVATE_KEY",
        "MILIU_RSA_PUBLIC_KEY",
    ],
    "payfm": ["PAYFM_API_BASE", "PAYFM_MERCHANT_ID", "PAYFM_KEY"],
    "sand": ["SAND_API_BASE", "SAND_MERCHANT_ID", "SAND_KEY"],
    "lakala": [
        "LAKALA_API_BASE",
        "LAKALA_MERCHANT_ID",
        "LAKALA_TERMINAL_ID",
        "LAKALA_API_KEY",
    ],
}
PROVIDERS["dual"] = PROVIDERS["wechat"] + PROVIDERS["alipay"]


def parse_env(path: Path):
    values = {}
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def main():
    if len(sys.argv) < 2:
        print("Usage: python check_payment_env.py <provider> [env-file]")
        print("provider: wechat|alipay|dual|miliu|payfm|sand|lakala")
        sys.exit(2)

    provider = sys.argv[1].lower()
    if provider not in PROVIDERS:
        print(f"unknown provider: {provider}")
        sys.exit(2)

    env_file = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".env")
    if not env_file.exists():
        print(f"env file not found: {env_file}")
        sys.exit(1)

    values = parse_env(env_file)
    required = BASE_KEYS + PROVIDERS[provider]
    missing = [key for key in required if not values.get(key)]

    if missing:
        print("missing required keys:")
        for key in missing:
            print(f"  - {key}")
        sys.exit(1)

    print(f"OK: {provider} required env keys are present")


if __name__ == "__main__":
    main()
