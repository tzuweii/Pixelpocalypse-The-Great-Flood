# Pixelpocalypse: The Great Flood

> 末日洪水淹沒城市，你駕著東拼西湊的改裝浮台漂流前進。
> 外面是廢墟，裡面是家。

**類型** Endless Runner · **視覺** HD Pixel Art · **平台** Web / Mobile Browser

---

## 快速開始

用瀏覽器直接打開 `index.html` 即可遊玩，不需要任何安裝。

## 資料夾說明

```
pixelpocalypse/
├── index.html          ← 遊戲主入口，直接開啟即可玩
├── docs/               ← 設計文件
├── src/                ← 所有遊戲程式碼
│   ├── core/           ← 引擎核心（主迴圈、物理、碰撞）
│   ├── vehicles/       ← 各載具定義與操作邏輯
│   ├── world/          ← 場景、地形、天氣、時間
│   ├── ui/             ← 介面、選單、解鎖畫面
│   └── utils/          ← 工具函式（像素繪製、粒子、存檔）
├── assets/             ← 靜態資源
│   ├── sprites/        ← 像素精靈陣列定義（JS 格式）
│   ├── audio/          ← 音效與音樂
│   └── fonts/          ← 像素字型
├── build/              ← 打包輸出（部署用）
└── tools/              ← 開發輔助工具
```

## 技術架構

- 純 HTML5 + JavaScript，零依賴
- Canvas 2D API 渲染
- localStorage 存檔
- 部署：Cloudflare Pages

