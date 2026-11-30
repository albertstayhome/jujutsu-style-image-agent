---
name: jujutsu-visual-card
description: 依照 AGENTS.md 固定角色、色票與手帳貼紙畫風，為《咒術迴戰》主題生成風格一致的學習圖卡（3:4）、簡報封面（16:9）或活動海報（2:3），並更新展示網頁與紀錄。
---

# `jujutsu-visual-card` Skill 工作流程

參考第 12 週課程投影片第 25 頁的「先想清楚做法 → 寫成 Skill」流程：

1. **先讀取固定規則**：完整讀取根目錄 `AGENTS.md` 與 `PROJECT_INSTRUCTIONS.md`，確認色票（`#0D1117`、`#F7F3E9`、`#E2B74B`、`#38BDF8`、`#7C3AED`、`#E63946`）與小咒造型。
2. **鎖定角色參考圖**：生圖時務必傳入 `assets/character_ref.png`，禁止只靠文字重抽角色。
3. **精簡文字提示詞**：只放簡短清晰的繁體中文標題與關鍵數字，避免長段落導致文字糊掉。
4. **品質與抗漂移檢查**：圖片生成後必須先以視覺檢查色調、描邊粗細、紙膠帶裝飾與繁體中文可讀性；若跑偏則微調提示詞重抽，並把修正前／後對比記進 `prompts/generation_log.md`。
5. **同步更新展示與驗證**：將新作品加入 `index.html` 並執行 `python scripts/verify_gallery.py` 確認零斷鏈。
