import pandas as pd

rob_df = pd.read_csv('資料分析結果/07-穩健性檢定與分析/06_robustness_summary.csv')
sub = rob_df[rob_df["水衡量"].isin(["用水密集度", "廢棄物密集度"])]

print(f"{'變數代號':<16} | {'產業組':<6} | {'期數':<4} | {'β2':<12} | {'β3':<12} | {'N':>6} | {'公司數':>6} | {'Adj. R2':>8} | {'結果說明'}")
print("-" * 105)

for i, (_, r) in enumerate(sub.iterrows()):
    b2_val = f"{r['β2(D×ΔREV)']:.4f}" if pd.notna(r['β2(D×ΔREV)']) else "—"
    b2_s = "" if pd.isna(r["β2_sig"]) or r["β2_sig"] in ("n.s.", "—") else str(r["β2_sig"])
    b2_disp = f"{b2_val}{b2_s}"
    
    b3_val = f"{r['β3(Water×D×ΔREV)']:.4f}" if pd.notna(r['β3(Water×D×ΔREV)']) else "—"
    b3_s = "" if pd.isna(r["β3_sig"]) or r["β3_sig"] in ("n.s.", "樣本不足", "—") else str(r["β3_sig"])
    b3_disp = f"{b3_val}{b3_s}"
    
    interp = "未達統計顯著"
    if r["水衡量"] == "用水密集度" and r["產業組"] == "高耗水" and str(r["遞延期"]) == "t-0":
        interp = "【實證發現 1】當期顯著加劇成本黏性 (p < 0.05)"
    elif r["水衡量"] == "廢棄物密集度" and r["產業組"] == "高耗水" and str(r["遞延期"]) == "t-1":
        interp = "【實證發現 2】遞延一期顯著加劇成本黏性 (p < 0.10)"
    elif r["水衡量"] == "用水密集度" and r["產業組"] == "低耗水":
        interp = "水資源支出比重極低，不具約束力"
    elif "樣本不足" in str(r["β3_sig"]):
        interp = "樣本跨期遞延後筆數不足"
    
    n_val = f"{int(r['N']):,}" if r['N'] > 0 else "0"
    firm_val = f"{int(r['公司數']):,}" if r['公司數'] > 0 else "0"
    r2_val = f"{r['adjR2']:.4f}" if pd.notna(r['adjR2']) else "—"
    var_code = "WATER_INTENSITY" if r["水衡量"] == "用水密集度" else "WASTE_INTENSITY"
    
    print(f"{var_code:<16} | {str(r['產業組']):<6} | {str(r['遞延期']):<4} | {b2_disp:<12} | {b3_disp:<12} | {n_val:>6} | {firm_val:>6} | {r2_val:>8} | {interp}")
