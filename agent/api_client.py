import httpx
def get_data(url: str) -> dict:
    response = httpx.get(url,timeout=10)
    #检查HTTP响应状态码
    if response.status_code != 200:
        raise Exception("HTTP request failed")
    if response.status_code == 200:
        return response.json()

def post_data(url: str, data: dict) -> dict:
    response = httpx.post(url, json=data,timeout=10)
    #检查HTTP响应状态码
    if response.status_code == 200:
        return response.json()
    #处理请求异常
    if response.status_code != 200:
        raise Exception("HTTP request failed")

def extract_title(data: dict) -> str:
    if "title" not in data:
        print("unknown tool")
    return data["title"]

