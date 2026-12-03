# Python 读取 .env 中的 API Key。
# 初始化 DeepSeek 客户端。
# 使用 chat.completions.create() 发送请求。
# DeepSeek 接收消息并生成回答。
# Python 解析 response.choices[0].message.content。
# 将真实回答返回给调用者。
import os
from dotenv import load_dotenv
from openai import OpenAI
from openai import (
    APITimeoutError,
    APIConnectionError,
    APIStatusError,
    OpenAIError
)
def call_llm(messages: list[dict]) -> str:
    # 初始化客户端
    # 发送 messages
    # 解析模型回答
    # 处理异常
    load_dotenv()
    api_key = os.getenv("DEEPSEEK_API_KEY")
    model =  os.getenv("DEEPSEEK_MODEL","deepseek-flash")
    client = OpenAI(
        api_key = api_key,
        base_url = "https://api.deepseek.com"
    )
    if not messages:
        raise ValueError("messages is empty")
    #检查API Key和模型配置
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=1024,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0,
        )
        return response.choices[0].message.content
    except APITimeoutError as e:
        raise APITimeoutError("API调用超时，请稍后再试")
     
    except APIConnectionError as e:
        raise APIConnectionError("API连接错误，请检查网络连接")
    
    except APIStatusError as e:
        raise APIStatusError("API状态错误，请稍后再试")
    
    except OpenAIError as e:
        raise OpenAIError("OpenAI错误，请稍后再试")
    

def mock_llm(messages: list[dict]) -> str:
    # 1. 获取最后一条消息
    # 2. 提取 content 字段
    # 3. 拼接模拟回答
    # 4. 返回字符串
    request = messages[-1]
    content = request['content']
    response = f" 模拟模型已收到：{content}"
    return response

message = [
    {"role": "system", "content": "你是科研助手"},
    {"role": "user", "content": "Hello"}
]
