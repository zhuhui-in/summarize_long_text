from pypdf import PdfReader

reader = PdfReader("DeepSeekMath_V2.pdf")
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

with open("DeepSeekMath_V2.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("Text extracted and saved to DeepSeekMath_V2.txt")