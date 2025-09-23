import os
from docling.document_converter import DocumentConverter
from huggingface_hub import login
from docling_core.types.doc import ImageRefMode
import json 
from utils import extract_headers_and_text
# Provide your actual token here
# login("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")
folder_path = "./data/input_documents"

for r,d,f in os.walk(folder_path):
    for file in f:
        if file.endswith(('.pdf','.PDF')):
            doc_name = file.replace('.pdf','').replace('.PDF','').strip()
            file_path = os.path.join(r,file)
            converter = DocumentConverter()
            doc_content = converter.convert(file_path).document.export_to_markdown()
            result = extract_headers_and_text(doc_content)
            with open ("./data/processed_documents/{}.json".format(doc_name),"w", encoding="utf-8") as fp:
                json.dump(result, fp, indent=4)



