from langgraph.graph import Graph
from src.parser import extract_text
from src.analyzer import analyze_resume

def build_workflow():
    graph = Graph()

    def load_files(resume_path, jd_path):
        resume_text = extract_text(resume_path)
        jd_text = extract_text(jd_path)
        return {"resume": resume_text, "jd": jd_text}

    def analyze(data):
        return analyze_resume(data["resume"], data["jd"])

    graph.add_node("load_files", load_files)
    graph.add_node("analyze", analyze)
    graph.add_edge("load_files", "analyze")

    return graph
