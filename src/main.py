# src/main.py
from dotenv import load_dotenv
load_dotenv()
import sys
import os

# Add the src folder to the system path
sys.path.append(os.path.dirname(__file__))


from graph_workflow import SimpleOrchestrator, build_langgraph_workflow, LANGGRAPH_AVAILABLE

def ensure_vectorstore():
    return os.path.exists("vector_store/faiss_index/index.faiss")

def run_cli():
    if not ensure_vectorstore():
        print("Vectorstore not found. Run `python src/ingest.py` first to build it from data/.")
        return
    if LANGGRAPH_AVAILABLE:
        print("Attempting to run via LangGraph workflow...")
        graph = build_langgraph_workflow()
        if graph:
            print("Graph-based workflow is configured. (Interactive demo uses simple orchestrator fallback.)")
    orchestrator = SimpleOrchestrator()
    print("CareerCompass ready. Type your career question (type 'exit' to quit).")
    while True:
        q = input("\nYou: ").strip()
        if not q:
            continue
        if q.lower() in ("exit","quit"):
            break
        print("Working ...")
        ans = orchestrator.handle_query(q)
        print("\nCareerCompass: \n")
        print(ans)
if __name__ == "__main__":
    run_cli()
def get_response(query: str):
    orchestrator = SimpleOrchestrator()

    # Some versions of SimpleOrchestrator use a different call method
    if hasattr(orchestrator, "run"):
        result = orchestrator.run(query)
    elif hasattr(orchestrator, "invoke"):
        result = orchestrator.invoke(query)
    elif hasattr(orchestrator, "__call__"):
        result = orchestrator(query)
    else:
        result = "Error: SimpleOrchestrator has no run or invoke method."

    return result

