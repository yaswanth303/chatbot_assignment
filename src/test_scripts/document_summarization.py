import os
import json
from utils import llm_chat_completion
import ast
from .retrieve_prompts_phoenix import retrieve_prompt

folder_path = "./data/processed_documents"
model_name = 'llama3.1:8b'
url = 'http://localhost:11434/api/chat'
final_result = {}
for r,d,f in os.walk(folder_path):
    for file in f:
        if file.endswith('.json'):
            doc_name = file.replace('.json','').strip()
            file_path = os.path.join(r,file)
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            data_headers = [k for k,v in data.items()]
            print('data_headers',data_headers)
            prompt = retrieve_prompt('document_summarization_prompt').messages[0]['content']
            prompt = prompt.replace('[data_headers]',str(data_headers))
            result = llm_chat_completion(url,model_name,prompt)
            final_result[doc_name] = ast.literal_eval(result)["summary"]


with open ("./data/summarization/summarization.json","w", encoding="utf-8") as fp:
    json.dump(final_result, fp, indent=4)

