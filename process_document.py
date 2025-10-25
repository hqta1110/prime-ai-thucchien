import re
import json

def chunk_document_by_chapter(file_path):
    """
    Reads a Vietnamese legal document, chunks it by chapters ("Chương"),
    and then by articles ("Điều") within each chapter.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Pattern to split the text by chapters. This captures the chapter line and its content.
    chapter_pattern = r'(Chương [IVXLCDM]+.*?)(?=Chương [IVXLCDM]+|\Z)'
    chapters_raw = re.findall(chapter_pattern, text, re.DOTALL)

    structured_data = []
    for chapter_text in chapters_raw:
        chapter_header_match = re.match(r'Chương ([IVXLCDM]+)\n(.*?)\n', chapter_text, re.DOTALL)
        if not chapter_header_match:
            continue

        chapter_number = chapter_header_match.group(1).strip()
        chapter_title = chapter_header_match.group(2).strip()
        
        chapter_content = chapter_text[chapter_header_match.end():].strip()

        # Pattern to find articles within the chapter content
        article_pattern = r'^(?:Điều|ĐIỀU) (\d+)\. (.*?)$'
        
        # Split the chapter content by articles
        article_splits = re.split(article_pattern, chapter_content, flags=re.MULTILINE)
        
        articles = []
        # The list is [content_before_article1, num1, title1, content1, num2, title2, content2, ...]
        # We start from the first captured group.
        for i in range(1, len(article_splits), 3):
            article_number = int(article_splits[i])
            article_title = article_splits[i+1].strip()
            # The content is the part following the title capture
            article_content = article_splits[i+2].strip()
            
            articles.append({
                "article_number": article_number,
                "title": article_title,
                "content": article_content
            })

        structured_data.append({
            "chapter_number": chapter_number,
            "chapter_title": chapter_title,
            "articles": articles
        })

    return structured_data

def save_to_json(data, output_path):
    """Saves the data to a JSON file."""
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    input_file = "raw.txt"
    output_file = "articles.json"
    
    parsed_data = chunk_document_by_chapter(input_file)
    save_to_json(parsed_data, output_file)
    
    print(f"Successfully processed {input_file} and saved {len(parsed_data)} chapters to {output_file}")
