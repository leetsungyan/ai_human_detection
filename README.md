# AI vs Human 文本分類工具

一個簡單的 AI vs Human 文章分類工具，可以判斷文本是由 AI 生成還是人類撰寫。

## 功能

- ✅ 輸入文本 → 即時顯示判斷結果
- ✅ 顯示 AI% 和 Human% 概率
- ✅ 視覺化進度條
- ✅ 使用預訓練模型（roberta-base-openai-detector）
- ✅ 支援 CPU 運行（無需 GPU）

## 安裝

### 1. 安裝依賴

```bash
pip install -r requirements.txt
```

### 2. 首次運行會自動下載模型（約 500MB）

```bash
python main.py
```

## 使用方法

### 方式 1: 命令行界面 (CLI)

1. 運行程式：
```bash
python main.py
```

2. 輸入或貼上要分析的文本，按 Enter

3. 查看結果：
```
分類結果
============================================================

  AI 生成:     85.32%
  人類撰寫:   14.68%

  AI     [█████████████████████████████████████████████     ]
  Human  [███████                                           ]

------------------------------------------------------------
  ✓ 判斷: 這段文本很可能是 AI 生成的 (信心度: 70.6%)
============================================================
```

### 方式 2: Streamlit 網頁界面

1. 運行 Streamlit 應用：
```bash
streamlit run streamlit_app.py
```

2. 瀏覽器會自動打開 `http://localhost:8501`

3. 在網頁中輸入文本並點擊「開始分析」

**🚀 部署到 Streamlit Cloud:**
查看 [STREAMLIT_DEPLOY.md](STREAMLIT_DEPLOY.md) 了解如何將應用部署到雲端。

## 測試範例

### AI 生成的文本
```
Artificial intelligence has revolutionized numerous industries by providing innovative solutions to complex problems. Machine learning algorithms enable systems to learn from data and make intelligent decisions without explicit programming. This technological advancement continues to shape the future of automation and data analysis.
```

### 人類撰寫的文本
```
hey so I went to the store today and it was kinda crazy lol. they were out of milk AGAIN. like seriously? anyway grabbed some other stuff and headed home. weather's been pretty nice lately btw
```

## 技術棧

- **Python 3.8+**
- **Transformers (Hugging Face)** - 預訓練模型
- **PyTorch** - 深度學習框架
- **roberta-base-openai-detector** - AI 文本檢測模型

## 注意事項

- 首次運行需要下載模型，可能需要幾分鐘
- 文本太短（少於 10 字元）可能影響準確度
- 模型準確度受限於訓練數據和 AI 生成模型版本

## OpenSpec

本專案使用 OpenSpec 進行開發管理。查看變更提案：
```bash
openspec list
openspec show add-text-classification
```
