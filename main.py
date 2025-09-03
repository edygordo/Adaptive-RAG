from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

if __name__ == "__main__":
    print("Hello Adaptive RAG!")
    print(app.invoke(input={"question": "What is Agent AI?"}))
