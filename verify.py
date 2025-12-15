"""
Simple verification script to test the text classifier
不需要安裝依賴就可以檢查代碼結構
"""

import ast
import os


def check_file_exists(filepath, description):
    """檢查檔案是否存在"""
    exists = os.path.exists(filepath)
    status = "✓" if exists else "✗"
    print(f"  {status} {description}: {filepath}")
    return exists


def check_python_syntax(filepath):
    """檢查 Python 語法是否正確"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
            ast.parse(code)
        print(f"  ✓ Python 語法檢查通過: {filepath}")
        return True
    except SyntaxError as e:
        print(f"  ✗ 語法錯誤 in {filepath}: {e}")
        return False
    except Exception as e:
        print(f"  ✗ 無法讀取 {filepath}: {e}")
        return False


def check_required_functions(filepath):
    """檢查必要的函數是否存在"""
    required_functions = [
        'load_model',
        'classify_text',
        'get_user_input',
        'validate_input',
        'display_results',
        'main'
    ]
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
            tree = ast.parse(code)
        
        # 找出所有函數定義
        functions = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)
        
        print(f"\n  已定義的函數:")
        missing = []
        for func in required_functions:
            if func in functions:
                print(f"    ✓ {func}")
            else:
                print(f"    ✗ {func} (缺少)")
                missing.append(func)
        
        return len(missing) == 0
        
    except Exception as e:
        print(f"  ✗ 無法分析 {filepath}: {e}")
        return False


def main():
    """主驗證流程"""
    print("=" * 60)
    print("AI vs Human 文本分類工具 - 驗證腳本")
    print("=" * 60)
    
    all_passed = True
    
    # 檢查檔案存在性
    print("\n1. 檢查必要檔案...")
    files_to_check = [
        ("main.py", "主程式"),
        ("requirements.txt", "依賴清單"),
        ("README.md", "說明文件"),
        ("test_samples.md", "測試範例"),
    ]
    
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_passed = False
    
    # 檢查 Python 語法
    print("\n2. 檢查 Python 語法...")
    if not check_python_syntax("main.py"):
        all_passed = False
    
    # 檢查必要函數
    print("\n3. 檢查必要函數...")
    if not check_required_functions("main.py"):
        all_passed = False
    
    # 檢查 requirements.txt 內容
    print("\n4. 檢查依賴...")
    required_packages = ['transformers', 'torch', 'numpy']
    try:
        with open('requirements.txt', 'r') as f:
            requirements = f.read().lower()
        
        for package in required_packages:
            if package in requirements:
                print(f"  ✓ {package}")
            else:
                print(f"  ✗ {package} (缺少)")
                all_passed = False
    except Exception as e:
        print(f"  ✗ 無法讀取 requirements.txt: {e}")
        all_passed = False
    
    # 總結
    print("\n" + "=" * 60)
    if all_passed:
        print("✓ 所有驗證測試通過！")
        print("\n下一步:")
        print("  1. 安裝依賴: pip install -r requirements.txt")
        print("  2. 運行程式: python main.py")
        print("  3. 使用 test_samples.md 中的範例進行測試")
    else:
        print("✗ 部分驗證測試失敗，請檢查上述錯誤")
    print("=" * 60)
    
    return all_passed


if __name__ == "__main__":
    import sys
    success = main()
    sys.exit(0 if success else 1)
