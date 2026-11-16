with open('generate_full_paper.py', 'r', encoding='utf-8') as f:
    text = f.read()

start_sec5 = text.find('add_section_heading(doc, "第五節 產業異質性交叉檢驗（核心學術發現）")')
end_sec5 = text.find('add_section_heading(doc, "第六節 經濟機制與實務討論")')

print("=== Section 5 in generate_full_paper.py ===")
print(text[start_sec5:end_sec5])
