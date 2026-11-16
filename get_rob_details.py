with open('資料分析結果/07-穩健性檢定與分析/06_robustness_results.txt', 'r', encoding='utf-8') as f:
    text = f.read()

models = text.split('=' * 78)
for m in models:
    if '用水密集度' in m and '高耗水' in m and 't-0' in m:
        print("=== 高耗水 用水密集度 t-0 ===")
        print(m.strip())
    elif '用水密集度' in m and '低耗水' in m and 't-0' in m:
        print("=== 低耗水 用水密集度 t-0 ===")
        print(m.strip())
    elif '廢棄物密集度' in m and '高耗水' in m and 't-1' in m:
        print("=== 高耗水 廢棄物密集度 t-1 ===")
        print(m.strip())
