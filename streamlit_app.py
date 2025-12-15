"""
Streamlit Web App for AI vs Human Text Classification
使用網頁界面進行文本分類
"""

import streamlit as st
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import os


@st.cache_resource
def load_model():
    """載入並緩存模型"""
    model_name = "roberta-base-openai-detector"
    
    # 獲取 Hugging Face Token（優先從 Streamlit secrets，然後環境變數）
    hf_token = None
    try:
        hf_token = st.secrets.get("HF_TOKEN")
    except:
        hf_token = os.environ.get("HF_TOKEN")
    
    # 載入模型時使用 token
    tokenizer = AutoTokenizer.from_pretrained(model_name, token=hf_token)
    model = AutoModelForSequenceClassification.from_pretrained(model_name, token=hf_token)
    model.eval()
    return tokenizer, model


def classify_text(text, tokenizer, model):
    """分類文本"""
    # 預處理文本
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512,
        padding=True
    )
    
    # 執行推理
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
    
    # 計算概率
    probabilities = torch.softmax(logits, dim=1)[0]
    
    # roberta-base-openai-detector: [Real/Human, Fake/AI]
    human_prob = probabilities[0].item() * 100
    ai_prob = probabilities[1].item() * 100
    
    return ai_prob, human_prob


def main():
    # 頁面配置
    st.set_page_config(
        page_title="AI vs Human 文本分類",
        page_icon="🤖",
        layout="centered"
    )
    
    # 標題
    st.title("🤖 AI vs Human 文本分類工具")
    st.markdown("使用 AI 模型判斷文本是由 AI 生成還是人類撰寫")
    
    # 側邊欄說明
    with st.sidebar:
        st.header("📖 使用說明")
        st.markdown("""
        1. 在下方文本框輸入要分析的文本
        2. 點擊「開始分析」按鈕
        3. 查看分析結果
        
        **注意事項：**
        - 文本長度建議 10 字以上
        - 首次使用會下載模型（約 500MB）
        - 結果僅供參考
        """)
        
        st.header("🔍 關於模型")
        st.markdown("""
        使用 `roberta-base-openai-detector` 
        預訓練模型進行文本分類。
        
        模型基於 RoBERTa 架構，訓練於
        大量 AI 生成和人類撰寫的文本數據。
        """)
    
    # 載入模型
    with st.spinner("正在載入模型..."):
        try:
            tokenizer, model = load_model()
            st.success("✓ 模型載入成功！")
        except Exception as e:
            st.error(f"❌ 模型載入失敗: {e}")
            st.info("""
            **解決方案：**
            
            這可能是 Hugging Face API 速率限制。請按以下步驟設置：
            
            1. 在 [Hugging Face](https://huggingface.co/settings/tokens) 創建免費帳號並獲取 token
            2. 在 Streamlit Cloud 的 App settings → Secrets 中添加：
               ```
               HF_TOKEN = "your_token_here"
               ```
            3. 重新部署應用
            
            本地測試可設置環境變數：`export HF_TOKEN=your_token`
            """)
            return
    
    # 文本輸入區
    st.subheader("📝 輸入文本")
    text_input = st.text_area(
        "請輸入或貼上要分析的文本：",
        height=200,
        placeholder="在此輸入文本...",
        help="建議輸入至少 10 個字元以獲得更準確的結果"
    )
    
    # 分析按鈕
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        analyze_button = st.button("🔍 開始分析", use_container_width=True)
    
    # 執行分析
    if analyze_button:
        if not text_input or text_input.strip() == "":
            st.warning("⚠️ 請輸入文本後再分析")
        elif len(text_input.strip()) < 10:
            st.warning("⚠️ 文本太短（少於 10 字元），結果可能不準確")
        else:
            with st.spinner("正在分析中..."):
                try:
                    ai_prob, human_prob = classify_text(text_input, tokenizer, model)
                    
                    # 顯示結果
                    st.subheader("📊 分析結果")
                    
                    # 使用列顯示百分比
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.metric(
                            label="🤖 AI 生成",
                            value=f"{ai_prob:.2f}%"
                        )
                    
                    with col2:
                        st.metric(
                            label="👤 人類撰寫",
                            value=f"{human_prob:.2f}%"
                        )
                    
                    # 進度條視覺化
                    st.markdown("#### 視覺化")
                    st.progress(ai_prob / 100, text=f"AI: {ai_prob:.2f}%")
                    st.progress(human_prob / 100, text=f"Human: {human_prob:.2f}%")
                    
                    # 判斷結果
                    st.markdown("---")
                    if ai_prob > human_prob:
                        confidence = ai_prob - human_prob
                        if ai_prob > 70:
                            st.success(f"✓ 判斷: 這段文本很可能是 **AI 生成的** (信心度: {confidence:.1f}%)")
                        else:
                            st.info(f"? 判斷: 這段文本可能是 AI 生成的 (信心度較低)")
                    else:
                        confidence = human_prob - ai_prob
                        if human_prob > 70:
                            st.success(f"✓ 判斷: 這段文本很可能是 **人類撰寫的** (信心度: {confidence:.1f}%)")
                        else:
                            st.info(f"? 判斷: 這段文本可能是人類撰寫的 (信心度較低)")
                    
                except Exception as e:
                    st.error(f"分析失敗: {e}")
    
    # 頁腳
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "Powered by RoBERTa | Built with Streamlit"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
