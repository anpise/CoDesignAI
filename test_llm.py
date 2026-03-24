"""Quick test to verify Ollama + qwen3:4b works."""
from backend.agents.llm import get_llm


def main():
    llm = get_llm()
    print(f"Model: {llm.model}")
    print(f"Base URL: {llm.base_url}")
    print("---")

    # Basic test
    response = llm.invoke("What is a microservice architecture? Answer in 2 sentences.")
    print(f"Response:\n{response.content}")
    print("---")

    # Streaming test
    print("Streaming:")
    for chunk in llm.stream("Name 3 cloud providers in a bullet list."):
        print(chunk.content, end="", flush=True)
    print("\n---")
    print("LLM provider working!")


if __name__ == "__main__":
    main()
