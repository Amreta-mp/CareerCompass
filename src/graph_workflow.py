# src/graph_workflow.py
# Try to use langgraph; if not available, fallback to a simple orchestrator
try:
    from langgraph import Graph, Agent, Edge  # hypothetical API
    LANGGRAPH_AVAILABLE = True
except Exception:
    LANGGRAPH_AVAILABLE = False

from retriever_agent import load_retriever
from answer_agent import answer_from_context

class SimpleOrchestrator:
    def __init__(self, vs_path="vector_store/faiss_index", k=4):
        self.retriever = load_retriever(vs_path, k=k)

    def handle_query(self, query):
        docs = self.retriever.invoke(query)
        ans = answer_from_context(query, docs)
        return ans

    def __call__(self, query: str):
        return self.handle_query(query)

def build_langgraph_workflow(vs_path="vector_store/faiss_index", k=4):
    if not LANGGRAPH_AVAILABLE:
        return None
    # The following is illustrative — actual langgraph API may differ.
    from retriever_agent import load_retriever as _load_retriever
    from answer_agent import answer_from_context as _answer_from_context
    graph = Graph()
    retr_agent = Agent(name="RetrieverAgent", func=lambda q: _load_retriever(vs_path, k).get_relevant_documents(q))
    answer_agent = Agent(name="AnswerAgent", func=lambda pair: _answer_from_context(pair["query"], pair["docs"]))
    graph.add_node(retr_agent)
    graph.add_node(answer_agent)
    graph.add_edge(Edge(retr_agent, answer_agent))
    return graph

if __name__ == "__main__":
    if LANGGRAPH_AVAILABLE:
        print("LangGraph available.")
    else:
        print("LangGraph not available — use SimpleOrchestrator.")
