# 咒術高專戰術視覺手札・統一風格圖像產生 Agent (`jujutsu-style-image-agent`)

> **TAICA 生成式 AI：文字與圖像生成的原理與實務｜Week 12 作業：統一風格圖像產生的 Agent**  
> **作者**：中央大學 電機二A 林鑫吾（`11450101010`）  
> **線上作品展覽頁（GitHub Pages）**：https://albertstayhome.github.io/jujutsu-style-image-agent/

本專案示範如何透過 **Google Gemini 技能（Skills，原 Gems）** 搭配固定風格指示（[`PROJECT_INSTRUCTIONS.md`](./PROJECT_INSTRUCTIONS.md)）、角色參考圖（[`assets/character_ref.png`](./assets/character_ref.png)）與專案規則文件（[`AGENTS.md`](./AGENTS.md)、[`SKILL.md`](./.agents/skills/jujutsu-visual-card/SKILL.md)），打造專門產生「《咒術迴戰》高專戰術視覺手札」統一風格圖像的 Agent，確保跨尺寸與跨用途輸出都能維持一致視覺語言。

## 📂 專案結構

```text
jujutsu-style-image-agent/
├── AGENTS.md                                      # Antigravity 專案指示（風格規則與防跑偏憲法）
├── PROJECT_INSTRUCTIONS.md                        # Gemini Gem / ChatGPT 專案通用版指令
├── .agents/skills/jujutsu-visual-card/SKILL.md    # 統一風格製圖 Skill
├── assets/
│   └── character_ref.png                          # 固定主角「小咒」角色設定參考圖 (1:1)
├── outputs/
│   ├── 00_drift_before_fix.png                    # 修正前對照：未鎖定規則與參考圖造成的風格跑偏
│   ├── 01_study_card_black_flash.png              # 作品 1（3:4 學習圖卡）：黑閃 0.000001 秒
│   ├── 02_slide_cover_domain.png                  # 作品 2（16:9 簡報封面）：咒力與領域展開
│   └── 03_poster_jujutsu_club.png                 # 作品 3（2:3 活動海報）：高專咒術研究社講座
├── prompts/
│   └── generation_log.md                          # 指令設定與風格漂移修正紀錄
├── scripts/
│   └── verify_gallery.py                          # 檔案與連結完整性驗證腳本
├── index.html                                     # 統一風格作品集展示網頁
└── .nojekyll
```

## ✅ 本機驗證

```bash
python scripts/verify_gallery.py
```
