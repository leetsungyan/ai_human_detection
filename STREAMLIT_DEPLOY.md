# 🚀 Streamlit 部署指南

## 📦 已完成的設置

✅ 創建 `streamlit_app.py` - Streamlit 網頁應用程式
✅ 更新 `requirements.txt` - 添加 Streamlit 依賴
✅ 創建 `.streamlit/config.toml` - 主題配置

---

## 🖥️ 本地測試

### 1. 安裝 Streamlit

```bash
pip install -r requirements.txt
```

### 2. 運行 Streamlit 應用

```bash
streamlit run streamlit_app.py
```

瀏覽器會自動打開 `http://localhost:8501`

---

## ☁️ 部署到 Streamlit Cloud

### 步驟 1: 推送代碼到 GitHub

確保所有文件已提交到 Git：

```bash
git add .
git commit -m "feat: Add Streamlit web interface"
git push
```

### 步驟 2: 部署到 Streamlit Cloud

1. 訪問 [streamlit.io/cloud](https://streamlit.io/cloud)
2. 使用 GitHub 帳號登入
3. 點擊 **"New app"**
4. 選擇您的 repository: `AI_human_detection`
5. 設置：
   - **Main file path**: `streamlit_app.py`
   - **Python version**: 3.9 或更高
6. 點擊 **"Deploy"**

### 步驟 3: 設置 Hugging Face Token（重要！）

> ⚠️ **必須設置 Token 以避免速率限制錯誤**

1. 在 [Hugging Face](https://huggingface.co/settings/tokens) 獲取免費 token
2. 在 Streamlit Cloud 應用頁面：
   - 點擊右上角 **"Settings"** (⚙️)
   - 選擇 **"Secrets"**
   - 添加以下內容：
     ```toml
     HF_TOKEN = "hf_your_token_here"
     ```
   - 點擊 **"Save"**
3. 應用會自動重新部署

詳細說明請參閱 [HF_TOKEN_SETUP.md](HF_TOKEN_SETUP.md)

### 步驟 4: 等待部署完成

- 首次部署需要 5-10 分鐘（下載模型）
- 部署完成後會獲得一個公開 URL
- 例如：`https://你的用戶名-ai-human-detection.streamlit.app`

---

## 🎨 Streamlit App 功能

### 用戶界面
- 📝 文本輸入區域
- 🔍 開始分析按鈕
- 📊 結果展示（百分比 + 進度條）
- 📖 側邊欄使用說明

### 技術特性
- ⚡ 模型緩存（`@st.cache_resource`）
- 🎨 自定義主題配色
- 📱 響應式設計
- 🔄 即時分析反饋

---

## ⚙️ 配置文件說明

### `.streamlit/config.toml`
設置應用程式的主題顏色和服務器選項：
- 主色調：紅色 (#FF4B4B)
- 背景色：白色
- 次要背景：淺灰色

---

## 💡 使用提示

### 本地開發
```bash
# 運行應用
streamlit run streamlit_app.py

# 指定端口
streamlit run streamlit_app.py --server.port 8502
```

### 查看日誌
Streamlit Cloud 會自動顯示部署日誌，可以查看模型下載進度和錯誤信息。

### 更新應用
只需推送新的 commit 到 GitHub，Streamlit Cloud 會自動重新部署。

---

## 🐛 常見問題

### Q: 部署失敗？
A: 檢查 `requirements.txt` 格式是否正確，確保所有依賴都有指定版本。

### Q: 模型加載很慢？
A: 首次部署會下載模型（約 500MB），後續訪問會使用緩存。

### Q: 記憶體不足？
A: Streamlit Cloud 免費版有 1GB RAM 限制，RoBERTa 模型可能接近這個限制。考慮使用較小的模型或升級計劃。

---

## 📋 檢查清單

部署前確認：
- [ ] `streamlit_app.py` 存在
- [ ] `requirements.txt` 包含 streamlit
- [ ] 代碼已推送到 GitHub
- [ ] 本地測試通過
- [ ] GitHub repository 設為 Public（或有 Streamlit Cloud 權限）

---

## 🎉 完成！

部署成功後，您可以：
- 分享應用 URL 給其他人使用
- 在 Streamlit Cloud 儀表板管理應用
- 查看應用使用統計
