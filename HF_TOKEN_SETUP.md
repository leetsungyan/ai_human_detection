# Hugging Face Token 設置指南

## 🔑 為什麼需要 Token？

Hugging Face 對匿名 API 請求有速率限制。使用 token 可以：
- 避免速率限制錯誤
- 提高下載速度
- 訪問更多模型

---

## 📝 獲取 Hugging Face Token

### 步驟 1: 創建帳號（如果還沒有）
訪問 https://huggingface.co/join 註冊免費帳號

### 步驟 2: 獲取 Token
1. 登入後訪問 https://huggingface.co/settings/tokens
2. 點擊 **"Create new token"**
3. Token 名稱：`ai_detection_app`
4. 類型選擇：**"Read"** (只需讀取權限)
5. 點擊 **"Create token"**
6. **複製並保存** token（只顯示一次！）

---

## ⚙️ 設置 Token

### 方式 1: Streamlit Cloud 部署

1. 在 Streamlit Cloud，進入您的應用
2. 點擊 **"Settings"** → **"Secrets"**
3. 添加以下內容：
   ```toml
   HF_TOKEN = "hf_your_token_here"
   ```
4. 點擊 **"Save"**
5. 應用會自動重新部署

### 方式 2: 本地測試

**Windows (PowerShell):**
```powershell
$env:HF_TOKEN="hf_your_token_here"
streamlit run streamlit_app.py
```

**Windows (CMD):**
```cmd
set HF_TOKEN=hf_your_token_here
streamlit run streamlit_app.py
```

**Linux/Mac:**
```bash
export HF_TOKEN=hf_your_token_here
streamlit run streamlit_app.py
```

或者在 `.bashrc` / `.zshrc` 中永久設置：
```bash
echo 'export HF_TOKEN=hf_your_token_here' >> ~/.bashrc
source ~/.bashrc
```

---

## ✅ 驗證設置

運行程式後，如果看到 "✓ 模型載入成功！"，表示 token 設置正確。

---

## 🔒 安全注意事項

- ❌ **不要**將 token 提交到 Git
- ❌ **不要**在代碼中硬編碼 token
- ✅ **務必**使用環境變數或 Streamlit Secrets
- ✅ Token 已自動添加到 `.gitignore`

---

## 🐛 常見問題

### Q: Token 格式是什麼？
A: 以 `hf_` 開頭，例如 `hf_AbCdEfGhIjKlMnOpQrStUvWxYz1234567890`

### Q: 還是出現速率限制？
A: 確認 token 設置正確，且在 Hugging Face 網站上驗證 token 有效

### Q: 本地測試沒問題，但 Streamlit Cloud 失敗？
A: 檢查 Streamlit Cloud Secrets 設置，確保格式正確且沒有多餘空格
