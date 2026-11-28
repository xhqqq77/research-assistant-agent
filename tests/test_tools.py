
# tests/test_tools.py

import unittest

from agent.tools import execute_tool


class TestTools(unittest.TestCase):

    # T01：测试加法
    def test_add(self):
        result = execute_tool(
            "add",
            {"a": 3, "b": 5}
        )

        self.assertEqual(result, 8)


    # T02：测试单词统计
    def test_count_words(self):
        result = execute_tool(
            "count_words",
            {"text": "hello agent"}
        )

        self.assertEqual(result, 2)


    # T03：测试空字符串
    def test_count_words_empty(self):
        result = execute_tool(
            "count_words",
            {"text": ""}
        )

        self.assertEqual(result, 0)


    # T04：测试论文搜索（不区分大小写）
    def test_search_papers(self):
        result = execute_tool(
            "search_papers",
            {"keyword": "MEMORY"}
        )

        expected = [
            "Memory-R1",
            "Retrieval-Driven Memory Reconsolidation"
        ]

        self.assertEqual(result, expected)


    # T05：测试没有匹配的论文
    def test_search_papers_not_found(self):
        result = execute_tool(
            "search_papers",
            {"keyword": "xyz"}
        )

        self.assertEqual(result, [])


    # T06：测试不存在的工具
    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            execute_tool(
                "unknown_tool",
                {}
            )


# 运行测试
if __name__ == "__main__":
    unittest.main()
