from agent.paper_extractor import extract_paper
from agent.llm_client import call_llm
#定义论文摘要、调用提取函数、打印返回值及其类型
def test_extract_paper():
    abstract = "Utility-Aware Memory Consolidation for LLM Agents Existing memory systems often rely on retrieval frequency to determine memory importance. We propose a utility-aware consolidation mechanism that incorporates retrieval history, actual memory usage, and downstream task performance. Our method aims to preserve rare but valuable memories while reducing redundant information. We evaluate the approach on multi-session question answering tasks."
    paper = extract_paper(abstract,call_llm)
    print(paper)

if __name__ == "__main__":
    test_extract_paper()
