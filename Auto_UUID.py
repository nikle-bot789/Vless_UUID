#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
أداة توليد UUID تلقائي لبروتوكول VLess
بمجرد تشغيلها، تولّد UUID صالح وتعرضه مع تكوين JSON جاهز.
"""

import uuid
import json

def generate_vless_uuid():
    """توليد UUID v4"""
    return str(uuid.uuid4())

def print_vless_snippet(uuid_str):
    """عرض تكوين JSON لبروتوكول VLess"""
    snippet = {
        "v": "2",
        "ps": "user",
        "add": "example.com",
        "port": "443",
        "id": uuid_str,
        "aid": "0",
        "net": "tcp",
        "type": "none",
        "host": "",
        "path": "",
        "tls": "tls"
    }

    print("\n==============================")
    print("🔑 UUID VLess تم توليده بنجاح:")
    print("==============================")
    print(f"{uuid_str}\n")

    print("📄 تكوين JSON جاهز:")
    print(json.dumps(snippet, ensure_ascii=False, indent=2))
    print("==============================\n")

def main():
    uuid_str = generate_vless_uuid()
    print_vless_snippet(uuid_str)

if __name__ == "__main__":
    main()
