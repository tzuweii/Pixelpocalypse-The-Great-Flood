# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 遊戲簡介

末日洪水 Endless Runner。玩家駕駛拼湊的改裝浮台在淹水城市中漂流，躲避障礙、累積距離並解鎖新載具。

## 執行方式

**無需安裝、無需建置**：直接用瀏覽器開啟 `index.html`。

開發輔助工具（不影響遊戲本體）：
- `tools/spriteEditor.html` — 像素精靈預覽與編輯
- `tools/paletteViewer.html` — 色盤瀏覽
- `tools/weatherPreview.html` — 天氣效果預覽

部署目標：Cloudflare Pages（`build/` 資料夾為輸出目錄）。

## 技術堆疊

純 HTML5 + Vanilla JavaScript，零外部依賴。Canvas 2D API 渲染，localStorage 存檔。

## 架構

### 核心迴圈（`src/core/`）

| 檔案 | 職責 |
|------|------|
| `main.js` | 遊戲狀態機（主選單 → 遊玩 → 死亡 → 解鎖）、主迴圈進入點 |
| `engine.js` | Canvas 渲染引擎、像素精靈系統 |
| `physics.js` | 浮力、碰撞偵測 |
| `camera.js` | 視角跟隨與捲動 |
| `input.js` | 鍵盤 / 觸控輸入統一介面 |

### 載具（`src/vehicles/`）

所有載具繼承 `vehicleBase.js`，個別檔案（`v01_shelfRaft.js` 等）覆寫物理參數與外觀。對應的精靈陣列定義在 `assets/sprites/vehicles/` 下同名檔案。

### 世界（`src/world/`）

| 檔案 | 職責 |
|------|------|
| `water.js` | 水面波動與水位上升 |
| `terrain.js` | 程序生成地形 |
| `weather.js` | 天氣狀態機（細雨、大雨、霧等） |
| `timeOfDay.js` | 晝夜循環與光照疊加 |
| `parallax.js` | 多層視差背景 |
| `background.js` | 背景建築繪製（使用 `assets/sprites/backgrounds/`） |
| `obstacles.js` | 障礙物生成與管理 |

### UI（`src/ui/`）

`menuMain.js` → `menuVehicle.js` → `unlockScreen.js`（解鎖流程），`hud.js` 顯示距離與天氣圖示。

### 工具函式（`src/utils/`）

| 檔案 | 職責 |
|------|------|
| `pixelDraw.js` | 基礎繪製 API（`px`、`rect`、`sprite`） |
| `palette.js` | 全域色彩常數 |
| `particles.js` | 粒子系統（水花、雨滴等） |
| `audio.js` | 音效播放封裝 |
| `math.js` | 遊戲用數學工具 |
| `saveLoad.js` | localStorage 存取封裝 |

## 精靈格式

精靈以 JS 二維陣列定義，每個數字對應 `palette.js` 中的色彩索引，`0` 代表透明。
定義檔放在 `assets/sprites/`，由 `engine.js` 中的 `sprite()` 函式讀取並繪製到 Canvas。

## 精靈圖 Prompt 規則

撰寫任何 `$generate2dsprite` prompt 前，必須以 `docs/SPRITE_PROMPT_RULES.md` 為最高規則權威。每個動作狀態各自獨立一份 prompt，idle 優先生成並作為後續狀態的 visual reference。

完整生成 SOP 見 `docs/VEHICLE_SPRITE_WORKFLOW.md`，Pipeline 標準文字見 `docs/VEHICLE_SPRITE_PIPELINE.md`。

**Canvas 標準：所有載具精靈固定輸出 512×512px。**
小型載具（V01）顯示 256px（scale = 0.5），中型 384px（0.75），大型 512px（1.0）。

## 載具新增流程

1. `assets/sprites/vehicles/vXX_name.js` — 定義精靈陣列
2. `src/vehicles/vXX_name.js` — 繼承 `vehicleBase.js`，設定物理與外觀參數
3. 在 `src/ui/menuVehicle.js` 與 `src/ui/unlockScreen.js` 中登記解鎖條件
