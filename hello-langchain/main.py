
from langchain.chat_models import init_chat_model



if __name__ == "__main__":
    llm = init_chat_model("gemini-2.5-flash-lite", model_provider="google_vertexai")
response= llm.invoke("what is the capital of France?")
response.pretty_print()
