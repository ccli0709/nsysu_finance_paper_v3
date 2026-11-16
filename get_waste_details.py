with open('資料分析結果/07-穩健性檢定與分析/06_robustness_results.txt', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('[廢棄物密集度｜高耗水｜t-1]')
print(text[pos:pos+600])
