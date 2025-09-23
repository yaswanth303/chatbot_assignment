from crewai import Task
from .agents import ContextRetrievalAgent, ContextualAnswerAgent
from ..retrieve_prompts_phoenix import retrieve_prompt


retrieval_task_description = retrieve_prompt('retrieval_task_description').messages[0]['content']
generate_answer_task_description = retrieve_prompt('generate_answer_task_description').messages[0]['content']

retrieval_task = Task(
    name= "Retrieve Context",
    description= retrieval_task_description,
    agent =ContextRetrievalAgent,
    expected_output= "{'retrieval_task_output': '<final answer with document and header citations>'}",
    verbose= True,
)

generate_answer_task = Task(
    name= "generate_answer",
    description= generate_answer_task_description,
    agent= ContextualAnswerAgent,
    expected_output= "{'generate_answer_task': '<One concise sentence answering the question with proper citation>'} ",
    verbose= True
)



