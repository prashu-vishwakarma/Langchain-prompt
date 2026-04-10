from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm =  HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1",
    temperature=0.5,
    max_new_tokens=200
)

model = ChatHuggingFace(llm=llm)

print("Chatbot Ready")

while True:
    user_input = input("You: ")
    if user_input == "exit":
        break

    result = model.invoke(user_input)
    print("AI: ", result.content)