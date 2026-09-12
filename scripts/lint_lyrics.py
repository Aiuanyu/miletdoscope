#!/usr/bin/env python3
"""歌詞筆記格式檢查（lint）。

依據 .agent/workflows/lyrics-work.md v3 的「交付前檢查表」。
格式一致性靠 AI 自律必敗，交給機器檢查。

用法：
    python3 scripts/lint_lyrics.py                 # 掃全部
    python3 scripts/lint_lyrics.py "Final Call"    # 掃單首（比對檔名子字串）
    python3 scripts/lint_lyrics.py --quiet         # 只印有問題的檔案
"""

import argparse
import glob
import os
import re
import sys
import unicodedata

LYRICS_DIRS = [
    '/Users/gjrobert/NAS/Obsidian/Main/titles/milet',
]
EXTRA_FILES = [
    '/Users/gjrobert/NAS/Obsidian/Main/titles/絆ノ奇跡.md',
    '/Users/gjrobert/NAS/Obsidian/Main/titles/コイコガレ.md',
]

# 非索引檔（不是歌詞筆記，跳過）
SKIP_BASENAMES = {'milet', 'agent_lyrics_log'}

VALID_STATUS = {'待貼詞', '待加工', '待驗收'}

# 容易與拉丁字母混淆的西里爾／希臘字母（見 v3 規範第六節）
CONFUSABLES = {
    'ё': 'ё 西里爾 → 應為 ë (U+00EB)',
    'е': 'е 西里爾 → 應為 e (U+0065)',
    'а': 'а 西里爾 → 應為 a (U+0061)',
    'о': 'о 西里爾 → 應為 o (U+006F)',
    'р': 'р 西里爾 → 應為 p (U+0070)',
    'с': 'с 西里爾 → 應為 c (U+0063)',
    'х': 'х 西里爾 → 應為 x (U+0078)',
    'ο': 'ο 希臘 → 應為 o (U+006F)',
}


def split_frontmatter(content):
    m = re.match(r'^---\n(.*?)\n---\n(.*)', content, re.DOTALL)
    if not m:
        return None, content
    return m.group(1), m.group(2)


def check_confusables(text, where):
    problems = []
    for ch, desc in CONFUSABLES.items():
        if ch in text:
            problems.append(f'{where}含易混淆字元 {desc}')
    return problems


def lint_file(filepath):
    """回傳 (errors, warnings)。"""
    errors, warnings = [], []
    basename = os.path.basename(filepath)[:-3]

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    frontmatter, body = split_frontmatter(content)
    if frontmatter is None:
        return ['缺少 YAML frontmatter'], []

    # --- 狀態欄位 ---
    is_validated = '已校正' in frontmatter
    status_match = re.search(r'^status:\s*(.+)$', frontmatter, re.MULTILINE)
    status = status_match.group(1).strip() if status_match else None

    if status and status not in VALID_STATUS:
        errors.append(
            f'status 值 `{status}` 不合法，須為 {"／".join(sorted(VALID_STATUS))}')
    if is_validated and status:
        errors.append('已校正與 status 並存；驗收時應刪除 status 那一行')
    if not is_validated and not status:
        warnings.append('既非已校正、也沒有 status，狀態不明')

    # --- 檔名／title 字元 ---
    errors += check_confusables(basename, '檔名')
    title_match = re.search(r'^title:\s*(.+)$', frontmatter, re.MULTILINE)
    if title_match:
        errors += check_confusables(title_match.group(1), 'title ')

    # --- 殘留註解與草稿 ---
    # AGENTS.md 的協作標記（如 `<!-- +Geminia -->`）是合法的，不算殘留。
    stripped = re.sub(r'<!--\s*\+[^>]*?-->', '', body)
    has_table = bool(re.search(r'^\|', stripped, re.MULTILINE))
    for m in re.finditer(r'<!--(.*?)(?:-->|$)', stripped, re.DOTALL):
        head = m.group(1).strip().split('\n')[0][:30]
        if has_table:
            errors.append(f'殘留 HTML 註解（可能把歌詞吃成註解）：`{head}…`')
        else:
            warnings.append(f'歌詞仍在註解內、尚未做成表格：`{head}…`')

    # --- 結構 ---
    if not re.search(r'^# \S', body, re.MULTILINE):
        warnings.append('缺 H1 標題')
    if '收錄專輯' not in body:
        warnings.append('缺「- 收錄專輯：」')

    if re.search(r'^#### 歌詞對照', body, re.MULTILINE):
        errors.append('`歌詞對照` 是 H4，規範要求 H2（網頁自動捲動依賴此標題）')
    elif not re.search(r'^## 歌詞對照', body, re.MULTILINE):
        errors.append('找不到 `## 歌詞對照`')

    if '參考資料' not in body:
        errors.append('缺 `#### 參考資料`（樂評無法溯源）')
    if '詞曲資訊' not in body:
        warnings.append('缺 `#### 詞曲資訊`')

    # --- 表格 ---
    rows = [ln for ln in body.split('\n')
            if ln.startswith('|') and ln.rstrip().endswith('|')]
    if not rows:
        # 施工中的檔案還沒有表格是正常的
        if status in ('待貼詞', '待加工'):
            warnings.append(f'尚無歌詞對照表格（施工中：{status}）')
        else:
            errors.append('找不到歌詞對照表格')
    else:
        header = rows[0]
        if '臺灣 Chinese 翻譯' not in header:
            warnings.append(f'表頭右欄非「臺灣 Chinese 翻譯」：{header.strip()}')
        for ln in rows:
            if ln.count('|') > 3 and '---' not in ln:
                warnings.append(f'表格列疑似多於兩欄：{ln.strip()[:60]}')
                break

    return errors, warnings


def collect_files(pattern=None):
    files = []
    for d in LYRICS_DIRS:
        files += sorted(glob.glob(os.path.join(d, '*.md')))
    files += [f for f in EXTRA_FILES if os.path.exists(f)]

    files = [f for f in files
             if os.path.basename(f)[:-3] not in SKIP_BASENAMES]

    if pattern:
        norm = unicodedata.normalize('NFC', pattern).lower()
        files = [f for f in files
                 if norm in unicodedata.normalize(
                     'NFC', os.path.basename(f)).lower()]
    return files


def main():
    ap = argparse.ArgumentParser(description='歌詞筆記格式檢查')
    ap.add_argument('pattern', nargs='?', help='只檢查檔名含此字串的檔案')
    ap.add_argument('--quiet', '-q', action='store_true',
                    help='只列出有問題的檔案')
    args = ap.parse_args()

    files = collect_files(args.pattern)
    if not files:
        print('找不到符合的檔案。')
        return 1

    n_err_files = 0
    n_warn_files = 0
    total_err = 0

    for filepath in files:
        errors, warnings = lint_file(filepath)
        name = os.path.basename(filepath)

        if errors:
            n_err_files += 1
            total_err += len(errors)
        if warnings:
            n_warn_files += 1

        if not errors and not warnings:
            if not args.quiet:
                print(f'✅ {name}')
            continue

        print(f'{"❌" if errors else "⚠️ "} {name}')
        for e in errors:
            print(f'    [錯誤] {e}')
        for w in warnings:
            print(f'    [警告] {w}')

    print(f'\n檢查 {len(files)} 檔：'
          f'{n_err_files} 檔有錯誤（共 {total_err} 項）、'
          f'{n_warn_files} 檔有警告。')
    return 1 if n_err_files else 0


if __name__ == '__main__':
    sys.exit(main())
