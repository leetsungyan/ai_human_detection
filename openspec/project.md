# Project Context

## Purpose
建立一個簡單的 AI vs Human 文章分類工具，用於檢測文本內容是由 AI 生成還是人類撰寫。
使用者可以輸入一段文本，系統會立即顯示判斷結果，包括 AI 生成的可能性百分比和人類撰寫的可能性百分比。

**主要目標：**
- 快速、簡單的文本分類
- 即時反饋（輸入 → 立即顯示結果）
- 清晰的百分比顯示（AI% / Human%）

## Tech Stack
- **Python 3.8+** - 主要開發語言
- **Transformers (Hugging Face)** - 預訓練模型用於文本分類
- **PyTorch** - 深度學習框架
- **CLI Interface** - 命令行界面（初期）
- 可能的模型選項：
  - roberta-base-openai-detector
  - GPT-2 Output Detector
  - 或其他 AI text detection 模型

## Project Conventions

### Code Style
- 遵循 **PEP 8** Python 代碼風格指南
- 使用 **Black** 進行代碼格式化
- 函數和變數命名使用 snake_case
- 類名使用 PascalCase
- 常量使用 UPPER_CASE

### Architecture Patterns
- **簡單優先**：初期使用單文件實現，避免過度設計
- **模組化設計**：將模型載入、文本處理、結果顯示分離
- **依賴注入**：模型可配置，方便未來更換不同的檢測模型

### Testing Strategy
- 使用範例文本進行手動測試
- 測試案例包括：
  - AI 生成的文本（ChatGPT/Claude 輸出）
  - 人類撰寫的文本
  - 混合內容
- 未來可加入自動化測試

### Git Workflow
- 使用 feature branches 進行開發
- Commit message 格式：`type: description` (e.g., `feat: add text classification`, `fix: improve accuracy`)
- 主要分支：main

## Domain Context
**AI Text Detection 領域知識：**
- AI 生成的文本通常具有較高的一致性和流暢度
- 檢測模型基於語言模式、詞彙選擇、句子結構等特徵
- 準確度受限於：
  - 訓練數據的品質和範圍
  - AI 生成模型的版本（如 GPT-3.5 vs GPT-4）
  - 文本長度（較短文本較難準確判斷）

**使用場景：**
- 學術誠信檢查
- 內容審核
- 研究和分析

## Important Constraints
- **簡單性優先**：保持工具簡單易用，不需複雜的 UI
- **本地運行**：避免依賴外部 API（降低成本和延遲）
- **即時響應**：處理時間應在幾秒內完成
- **資源限制**：考慮在沒有 GPU 的環境下運行

## External Dependencies
- **Hugging Face Models** - 預訓練的 AI 檢測模型
- **PyTorch** - 模型推理引擎
- **Transformers 庫** - 模型載入和處理
