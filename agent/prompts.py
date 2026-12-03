# agent/prompts.py
#从论文摘要中提取title，research_problem,method,benchmark,conclusion,keywords
#要求:
# 只返回 JSON 对象
# 原文没有提供某个字段，则返回 null
# 关键词缺失时返回空列表，不允许编造信息
def build_paper_prompt(abstract: str) -> str:
    # 1：定义任务指令
    prompt = """
你是一名专业的学术论文分析助手。

请根据提供的论文摘要，提取以下六个字段：

1. title:
   论文标题，只提取原文明确提供的标题。

2. research_problem:
   论文试图解决的核心研究问题。

3. method:
   作者提出的核心方法和机制，不要自行扩展。

4. benchmark:
   只提取原文明确提及的数据集或评测基准名称。
   普通任务类型不能作为 benchmark。
   没有明确名称时返回 null。

5. conclusion:
   提取原文明确提供的实验结果或研究结论。
   注意区分研究目标、方法描述和实验结论。
   如果摘要只描述研究目标，没有提供结果，
   则返回 null。

6. keywords:
   提取 3-5 个最核心的研究关键词。
   优先保留研究领域、核心方法和关键机制。

严格遵守以下要求：
- 只能依据原文提取信息。
- 不允许编造实验结果或数据集名称。
- 不确定的信息返回 null。
- keywords 必须是列表。
- 只返回合法 JSON，不要添加 Markdown 代码块。

论文摘要：
"""

    # 4：返回完整 Prompt
    return prompt

