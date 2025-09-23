"""RAGAS evaluation script using Ollama LLM and Crew orchestrator."""

import asyncio
from datasets import Dataset
from ragas import evaluate, EvaluationDataset
from ragas.metrics import LLMContextRecall, Faithfulness, FactualCorrectness
from ragas.llms import LangchainLLMWrapper
from langchain_community.llms import Ollama
from src.crew_orchestrator import crew_run_for_evaluation

# Set asyncio event loop policy for Windows compatibility
asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


def main():
    """Main function to run evaluation."""

    # Initialize Ollama LLM with timeout (in seconds)
    ollama_llm = Ollama(
        model="llama3.2:1b",
        base_url="http://localhost:11434",  # Replace with your Docker URL if different
        timeout=1000  # Increase timeout to avoid hanging requests
    )

    # Wrap the LLM for RAGAS evaluation
    evaluator_llm = LangchainLLMWrapper(ollama_llm)

    # Load evaluation dataset from JSONL
    dataset_path = r"C:\Users\yaswa\Desktop\nb\chatbot_assignment\src\data\eval_dataset.jsonl"
    dataset = Dataset.from_json(dataset_path)

    # Prepare evaluation data
    eval_dataset = []
    for entry in dataset:
        question = entry.get("question")
        ground_truth = entry.get("ground_truth")

        # Retrieve answer and context using Crew orchestrator
        answer, context = crew_run_for_evaluation(question)

        eval_dataset.append({
            "user_input": question,
            "retrieved_contexts": [context],
            "response": answer,
            "reference": ground_truth
        })

    # Convert to RAGAS EvaluationDataset
    evaluation_dataset = EvaluationDataset.from_list(eval_dataset)
    # Optional: save dataset with answers
    # evaluation_dataset.to_json("eval_dataset_with_answers.json")

    # Run the RAGAS evaluation with selected metrics
    print("Evaluating the results with RAGAS...")
    result = evaluate(
        dataset=evaluation_dataset,
        metrics=[LLMContextRecall(), Faithfulness(), FactualCorrectness()],
        llm=evaluator_llm
    )

    # Print evaluation results
    print(result)


if __name__ == "__main__":
    main()
