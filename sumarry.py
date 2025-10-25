import json
from utils import generate_text
with open('articles.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Read cheapter
for chapter in data:
    chapter_title = chapter.get("chapter_title", "").strip()
    if not chapter_title:
        continue  # Skip if chapter title is empty

    # Print chapter title
    print(f">> Chapter {chapter['chapter_number']}: {chapter_title}\n")

    # Join all contents of articles in the chapter with article titles and content
    chapter_content = ""
    for article in chapter['articles']:
        article_title = article['title'].strip()
        article_content = article['content'].strip()
        chapter_content += f"Điều {article['article_number']}. {article_title}\n{article_content}\n\n"
    
    # Generate summary for the chapter
    prompt = f"Tóm tắt ngắn gọn nội dung sau:\n\n{chapter_content}\n\nTóm tắt bằng tiếng Việt:"
    summary = generate_text(prompt, model="gemini-2.5-flash", api_key="sk-ojxRdEj9wP3mShvCQQyyXA")
    cheapter['summary'] = summary.strip()

with open('sumarry.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)