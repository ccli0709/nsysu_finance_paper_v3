with open('generate_full_paper.py', 'r', encoding='utf-8') as f:
    text = f.read()

start_ch5 = text.find('def build_chapter_5')
end_ch5 = text.find('def build_back_matter')
print("=== Chapter 5 Text in generate_full_paper.py ===")
print(text[start_ch5:end_ch5])
