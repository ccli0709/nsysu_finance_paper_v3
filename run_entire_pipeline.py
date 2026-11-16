# -*- coding: utf-8 -*-
"""
run_entire_pipeline.py
----------------------
完整執行 01 至 06 數據分析流水線，重新生成「全年度年化累計 ROA」之所有數據集與迴歸結果。
"""
import os
import sys
import subprocess
import pandas as pd

scripts = [
    ("步驟 1：資料拆解與合併（年化 ROA 四季加總）", r"資料分析結果\02-資料拆解與合併\01_merge_tej_data.py"),
    ("步驟 2：特徵工程與變數建構（縮尾處理）", r"資料分析結果\03-特徵工程與變數建構\02_feature_engineering.py"),
    ("步驟 3：樣本篩選與產業統計", r"資料分析結果\04-樣本篩選與產業統計\03_sample_selection.py"),
    ("步驟 4：模型變數與交乘項建構", r"資料分析結果\05-模型變數與交乘項建構\04_build_model_variables.py"),
    ("步驟 5：實證迴歸模型分析", r"資料分析結果\06-實證迴歸模型分析\05_run_regressions.py"),
    ("步驟 6：穩健性檢定與分析（時間落差與產業異質性）", r"資料分析結果\07-穩健性檢定與分析\06_robustness_checks.py"),
]

for desc, script_path in scripts:
    print(f"\n========================================================")
    print(f"正在執行：{desc}...")
    print(f"腳本：{script_path}")
    print(f"========================================================")
    res = subprocess.run([sys.executable, script_path], capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        print(f"❌ 執行失敗！錯誤訊息：\n{res.stderr}")
        sys.exit(1)
    else:
        print(f"✅ 執行成功！輸出摘要：\n{res.stdout[-500:] if len(res.stdout) > 500 else res.stdout}")

print("\n🎉 全流程數據管線執行完畢！正在檢驗最新 04_model_data.csv 中 ROA 之統計分佈...")
model_df = pd.read_csv(r"資料分析結果\05-模型變數與交乘項建構\04_model_data.csv", low_memory=False)
print("\n=== 新版 ROA 敘述統計 ===")
print(model_df["ROA"].describe())
print(f"ROA 平均值: {model_df['ROA'].mean():.4f}%")
print(f"ROA 中位數: {model_df['ROA'].median():.4f}%")
print(f"ROA P25: {model_df['ROA'].quantile(0.25):.4f}%")
print(f"ROA P75: {model_df['ROA'].quantile(0.75):.4f}%")
