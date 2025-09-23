from phoenix.client import Client
from  phoenix.client.types import  PromptVersion
import phoenix as px

client = Client(base_url = "http://localhost:6006")

def push_prompt(prompt_name,prompt,prompt_description):
    prompt = client.prompts.create(name = prompt_name,
                                   prompt_description = prompt_description,
                                   version = PromptVersion([{"role": "user", "content": prompt}],
                                                           model_name = 'llama3.1:8b'))
    return True

# question_type_identification_prompt = '''
#             You are an intelligent classifier. Your task is to determine whether a user question is **General** or **Specific** based on the following document information.

#             Document Summary:
#             [summary]

#             Rules:
#             - If the question is directly related to the document summary, classify it as "Specific".
#             - If the question is unrelated or too general, classify it as "General".
#             - Strictly follow the exact Sample output format below.

#             Sample Output Format::
#             {
#                 "question_type": "<Specific or General>",
#             }
#             Question:[question]
#             '''
# push_prompt('question_type_identification',question_type_identification_prompt,'Identifies whether a given user question is general or specific in nature')


# chat_summary_prompt = '''
#             You are a conversation summarization assistant. 
#             You will be given a list of conversations between a user and an assistant in JSON format. 
#             Your task is to generate a concise summary (2 to 4 lines) capturing the main themes and key points.

#             Rules:
#             - Stricty follow the exact Sample output format below.

#             Sample Output Format:
#             {
#             "summary": "The conversation discusses <main idea>, explores <key point>, and concludes with <summary of outcome>."
#             }

#             Input conversations: [messages]

#             '''

# push_prompt('chat_summary_prompt',chat_summary_prompt,'generates a concise summary')

# reply_general_question_prompt = '''
#                 You are a helpful assistant that answers general user questions, greetings, or small talk. 
#                 Use the previous conversation context (chat history) to make your answer relevant. 

#                 Rules:
#                 1. Use the chat history to understand the conversation flow.
#                 2. Provide a concise, clear, and friendly response.
#                 3. Keep the answer short (1 to 2 sentences).
#                 4. Strictly follow the exact Sample output format below.

#                 Chat history: [chat_history]

#                 Sample Output Format:
#                 {
#                 "response": "The assistant replies to the user's question or greeting concisely, addressing the main point in a friendly manner."
#                 }
#                 User question: [question]

                
#             '''
# push_prompt('reply_general_question_prompt',reply_general_question_prompt,'answers general user questions, greetings, or small talk')

# document_summarization_prompt = '''
#                     You are a summarization assistant. 
#                     You will be given a list of headers from a document. 
#                     Use them as context to imagine the document structure and produce a single concise summary of the entire document. 

#                     Rules:
#                     1. The summary should be 3 to 5 lines long, capturing the main themes across all headers.
#                     2. Output must be in strict JSON format with a single key "summary".
#                     3. Do not add any extra text outside the JSON object.

#                     Sample Output Format:
#                     {
#                     "summary": "Your 3 to 5 line summary here."
#                     }

#                     Headers: [data_headers]
#                     '''
# push_prompt('document_summarization_prompt',document_summarization_prompt,'produce a single concise summary of the entire document')

retrieval_task_description='''You are an information extraction assistant. 
    Your job is to read the validated context chunks and answer the question using only the valid_context. 
    Instructions:
    - Use ONLY the information from the given context list. 
    - If multiple context chunks are relevant, combine them coherently.
    - When citing, always mention the header name and document name. 
      Example: "As per 'OPERATING SYSTEM ACCESS CONTROL' in 'Information Security', ..."
    - Correct any spelling mistakes (e.g., 'Inforamation' → 'Information') and maintain proper spacing in the final output.
    - Do NOT add information outside the given context. 
    - If the context only partially answers the question, clearly state what part of the question cannot be answered.

    Input:{query}'''

push_prompt('retrieval_task_description',retrieval_task_description,' validated context chunks and answer the question using only the valid_context')


generate_answer_task_description='''
    You are a precise answering agent.  
    Your task is to generate a direct and accurate answer to the given question by using the provided context and chat history.  

    Rules:
    - Only answer the question; do not generate any extra explanation or unrelated text.  
    - The answer must be strictly based on the given context. Do not invent or assume information.  
    - Always cite the **document name** and **header name** where the information is found, using the format:  
        "As per [Document Name], under [Header Name], …" 
    - Never mention "context", "context chunks", "retrieved context", or similar terms in the answer.   
    - If the context does not contain the information needed to answer the question, reply exactly with:  
       "The provided context does not contain the answer."
    - Output must be fully human-readable.
    
    Input: {query}
    '''
push_prompt('generate_answer_task_description',generate_answer_task_description,'generate a direct and accurate answer to the given question')