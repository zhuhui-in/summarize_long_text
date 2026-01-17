import sys
import json
from ebooklib import epub
import ebooklib
from bs4 import BeautifulSoup

def extract_all_text(epub_path):
    # Read the EPUB file
    book = epub.read_epub(epub_path)
    full_text = []

    # Extract and save book metadata and spine
    book_info = {
        "title": "",
        "author": "",
        "language": "",
        "publisher": "",
        "description": "",
        "isbn": "",
        "spine": []
    }

    # Extract basic metadata
    metadata = book.metadata
    if 'http://purl.org/dc/elements/1.1/' in metadata:
        dc_metadata = metadata['http://purl.org/dc/elements/1.1/']
        if 'title' in dc_metadata and dc_metadata['title']:
            book_info["title"] = dc_metadata['title'][0][0] if dc_metadata['title'][0] else ""
        if 'creator' in dc_metadata and dc_metadata['creator']:
            book_info["author"] = dc_metadata['creator'][0][0] if dc_metadata['creator'][0] else ""
        if 'language' in dc_metadata and dc_metadata['language']:
            book_info["language"] = dc_metadata['language'][0][0] if dc_metadata['language'][0] else ""
        if 'publisher' in dc_metadata and dc_metadata['publisher']:
            book_info["publisher"] = dc_metadata['publisher'][0][0] if dc_metadata['publisher'][0] else ""
        if 'description' in dc_metadata and dc_metadata['description']:
            book_info["description"] = dc_metadata['description'][0][0] if dc_metadata['description'][0] else ""
        if 'source' in dc_metadata and dc_metadata['source']:
            book_info["isbn"] = dc_metadata['source'][0][0] if dc_metadata['source'][0] else ""

    # Extract spine (reading order)
    book_info["spine"] = [i[0] for i in book.spine]

    # Save to JSON file
    with open('product/book_info.json', 'w', encoding='utf-8') as f:
        json.dump(book_info, f, ensure_ascii=False, indent=2)

    # Iterate through all items in the book
    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
        # Check if the item is a document (HTML/XHTML content)
        # Get the content as a string
        html_content = item.get_body_content().decode('utf-8')
        # Parse HTML with BeautifulSoup to extract text
        soup = BeautifulSoup(html_content, 'html.parser')
        text = soup.get_text()
        if text.strip() == '' or text.find("nav") >= 0:
            continue
        with open('product/' + item.file_name.replace('.xhtml', '.txt'), 'w', encoding='utf-8') as f:
            f.write(text)


# Check command line arguments
if len(sys.argv) != 2:
    print("Usage: python extract_text_from_epub.py <epub_file>")
    print("Example: python extract_text_from_epub.py Le_Syndrome_du_spaghetti.epub")
    sys.exit(1)

epub_file = sys.argv[1]
extract_all_text(epub_file)
