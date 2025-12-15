"""
AI vs Human Text Classification Tool
使用預訓練模型判斷文本是由 AI 生成還是人類撰寫
"""

import sys
import os
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np


class TextClassifier:
    """文本分類器類別，負責載入模型和執行分類"""
    
    def __init__(self, model_name="roberta-base-openai-detector"):
        """
        初始化分類器
        
        Args:
            model_name: Hugging Face 模型名稱
        """
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
        
    def load_model(self):
        """載入預訓練模型和 tokenizer"""
        print(f"正在載入模型 {self.model_name}...")
        print("(首次運行會下載模型，可能需要幾分鐘)")
        
        # 獲取 Hugging Face Token（如果有）
        hf_token = os.environ.get("HF_TOKEN")
        
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name, token=hf_token)
            self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name, token=hf_token)
            self.model.eval()  # 設置為評估模式
            print("✓ 模型載入成功！\n")
        except Exception as e:
            print(f"✗ 模型載入失敗: {e}")
            print("\n提示:")
            print("1. 確保已安裝依賴: pip install -r requirements.txt")
            print("2. 如遇到速率限制，請設置 HF_TOKEN 環境變數")
            print("   - 在 https://huggingface.co/settings/tokens 獲取 token")
            print("   - Windows: set HF_TOKEN=your_token")
            print("   - Linux/Mac: export HF_TOKEN=your_token")
            sys.exit(1)
    
    def classify_text(self, text):
        """
        分類文本
        
        Args:
            text: 要分類的文本
            
        Returns:
            tuple: (ai_probability, human_probability)
        """
        if not self.model or not self.tokenizer:
            raise RuntimeError("模型尚未載入，請先調用 load_model()")
        
        # 預處理文本
        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True
        )
        
        # 執行推理
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            
        # 計算概率
        probabilities = torch.softmax(logits, dim=1)[0]
        
        # roberta-base-openai-detector: [Real/Human, Fake/AI]
        human_prob = probabilities[0].item() * 100
        ai_prob = probabilities[1].item() * 100
        
        return ai_prob, human_prob


def get_user_input():
    """獲取使用者輸入的文本"""
    print("=" * 60)
    print("AI vs Human 文本分類工具")
    print("=" * 60)
    print("\n請輸入要分析的文本，按 Enter 開始分析：\n")
    
    try:
        text = input().strip()
        return text
    except EOFError:
        return ""


def validate_input(text):
    """驗證輸入文本"""
    if not text or text.isspace():
        return False, "錯誤: 輸入不能為空白"
    
    if len(text) < 10:
        return False, "警告: 文本太短（少於 10 字元），結果可能不準確"
    
    return True, None


def display_results(ai_prob, human_prob):
    """顯示分類結果"""
    print("\n" + "=" * 60)
    print("分類結果")
    print("=" * 60)
    
    # 顯示百分比
    print(f"\n  AI 生成:    {ai_prob:6.2f}%")
    print(f"  人類撰寫:  {human_prob:6.2f}%")
    
    # 顯示視覺化進度條
    ai_bar_length = int(ai_prob / 2)
    human_bar_length = int(human_prob / 2)
    
    print(f"\n  AI     [{'█' * ai_bar_length}{' ' * (50 - ai_bar_length)}]")
    print(f"  Human  [{'█' * human_bar_length}{' ' * (50 - human_bar_length)}]")
    
    # 判斷結果
    print("\n" + "-" * 60)
    if ai_prob > human_prob:
        confidence = ai_prob - human_prob
        if ai_prob > 70:
            print(f"  ✓ 判斷: 這段文本很可能是 AI 生成的 (信心度: {confidence:.1f}%)")
        else:
            print(f"  ? 判斷: 這段文本可能是 AI 生成的 (信心度較低)")
    else:
        confidence = human_prob - ai_prob
        if human_prob > 70:
            print(f"  ✓ 判斷: 這段文本很可能是人類撰寫的 (信心度: {confidence:.1f}%)")
        else:
            print(f"  ? 判斷: 這段文本可能是人類撰寫的 (信心度較低)")
    
    print("=" * 60 + "\n")


def main():
    """主程式"""
    # 初始化分類器
    classifier = TextClassifier()
    classifier.load_model()
    
    # 獲取使用者輸入
    text = get_user_input()
    
    # 驗證輸入
    is_valid, error_msg = validate_input(text)
    if not is_valid:
        print(f"\n{error_msg}")
        print("\n程式結束。")
        return
    
    # 執行分類
    print("\n正在分析...")
    try:
        ai_prob, human_prob = classifier.classify_text(text)
        
        # 顯示結果
        display_results(ai_prob, human_prob)
        
    except Exception as e:
        print(f"\n✗ 分類失敗: {e}")


if __name__ == "__main__":
    main()
