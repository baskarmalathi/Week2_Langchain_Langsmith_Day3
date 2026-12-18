from langchain_openai import ChatOpenAI
# import os

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
    "What is Artificial Intelligence? Explain in 2 sentences.",
    "Explain the difference between AI, machine learning with examples.",
    "Explain how Agentic AI works, including its architecture, tools and components used. Provide real world example.",
]

for i, prompt in enumerate(prompts, start=1):
    print(f"Question {i}: {prompt}")
    response = llm.invoke(prompt)
    print(f"Answer {i}: {response.content}")
    