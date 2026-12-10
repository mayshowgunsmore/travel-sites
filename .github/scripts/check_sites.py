#!/usr/bin/env python3
"""旅遊互動網站成品 repo（travel-sites）自動檢查。

usage: python3 .github/scripts/check_sites.py [REPO_ROOT]
"""
import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..'))
ERR, OK = [], []

SECRET = re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN [A-Z ]*PRIVATE KEY-----')
FORBIDDEN_FILES = {'.env', '交接.md', '工作紀錄.md', 'private-notes.md', 'firebase-config.json'}


def bad(msg, detail=''):
    ERR.append(msg)
    print('❌ ' + msg)
    if detail:
        print('   ' + detail.replace('\n', '\n   ')[-2000:])


def good(msg):
    OK.append(msg)
    print('✅ ' + msg)


# 1. 入口頁存在
if os.path.exists(os.path.join(ROOT, 'index.html')):
    good('根目錄 index.html 存在')
else:
    bad('缺少根目錄 index.html')

# 2. 檢查所有 HTML 基本完整度與安全檢查
html_count = 0
broken_html, secret_hits, forbidden_hits = [], [], []
for dirpath, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d != '.git']
    for fn in files:
        f = os.path.join(dirpath, fn)
        rel = os.path.relpath(f, ROOT)
        if fn in FORBIDDEN_FILES:
            forbidden_hits.append(rel)
        if os.path.getsize(f) > 20 * 1024 * 1024:
            continue
        try:
            s = open(f, encoding='utf-8').read()
        except (UnicodeDecodeError, OSError):
            continue
        if SECRET.search(s):
            secret_hits.append(rel)
        if fn.endswith('.html'):
            html_count += 1
            if '<html' not in s.lower() or '</html>' not in s.lower():
                broken_html.append(rel)

if broken_html:
    bad('HTML 檔案結構不完整', '\n'.join(broken_html))
else:
    good(f'HTML 檔案檢查通過（共 {html_count} 份）')

if secret_hits:
    bad('偵測到疑似 token 或私鑰', '\n'.join(secret_hits))
elif forbidden_hits:
    bad('公開網站 repo 出現不該放的私人檔案', '\n'.join(forbidden_hits))
else:
    good('公開 repo 安全檢查通過（無 token 或私人檔案）')

print(f'\n結果：{len(OK)} 通過，{len(ERR)} 錯誤')
sys.exit(1 if ERR else 0)
