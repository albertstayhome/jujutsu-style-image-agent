#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/verify_gallery.py — 驗證 Week 12 專案文件、圖片資產與 index.html 連結完整性。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_DOCS = [
    "AGENTS.md",
    "PROJECT_INSTRUCTIONS.md",
    "README.md",
    ".nojekyll",
    ".agents/skills/jujutsu-visual-card/SKILL.md",
    "prompts/generation_log.md",
    "index.html",
]

REQUIRED_IMAGES = [
    "assets/character_ref.png",
    "outputs/00_drift_before_fix.png",
    "outputs/01_study_card_black_flash.png",
    "outputs/02_slide_cover_domain.png",
    "outputs/03_poster_jujutsu_club.png",
]


def main() -> int:
    print("=== [Week 12] 執行統一風格生圖專案完整性驗證 ===")
    errors: list[str] = []

    for rel in REQUIRED_DOCS:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"缺少必要文件：{rel}")
        elif rel != ".nojekyll" and p.stat().st_size == 0:
            errors.append(f"文件為空：{rel}")
        else:
            print(f"  -> [OK] {rel} ({p.stat().st_size:,} bytes)")

    for rel in REQUIRED_IMAGES:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"缺少或無效圖片：{rel}")
        else:
            print(f"  -> [OK] {rel} ({p.stat().st_size:,} bytes)")

    idx_path = ROOT / "index.html"
    if idx_path.exists():
        html = idx_path.read_text(encoding="utf-8")
        srcs = re.findall(r'<img[^>]+src="([^"]+)"', html)
        print(f"  -> 檢查 index.html 內 {len(srcs)} 個 <img> 標籤")
        for s in srcs:
            target = (ROOT / s).resolve()
            if not target.exists():
                errors.append(f"index.html 圖片路徑不存在：{s}")
        for img_rel in REQUIRED_IMAGES:
            if img_rel not in srcs:
                errors.append(f"index.html 未展示必要圖片：{img_rel}")

    if errors:
        print(f"\n[FAIL] 發現 {len(errors)} 項錯誤：")
        for e in errors:
            print(f"  ❌ {e}")
        return 1

    print("\n[PASS] 驗證全數通過！所有規則文件、5 張 PNG 圖檔與展示網頁連結皆完整無誤。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
