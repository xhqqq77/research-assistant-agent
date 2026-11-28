import httpx
def get_data(url: str) -> dict:
    try:
        response = httpx.get(url, timeout=10)
        # 自动检查 HTTP 状态码
        response.raise_for_status()
        # 返回 JSON 数据
        return response.json()
    except httpx.HTTPError as e:
        raise RuntimeError(f"GET request failed: {e}") from e

def post_data(url: str, data: dict) -> dict:
    try:
        response = httpx.post(
            url,
            json=data,
            timeout=10
        )
        # 自动检查 HTTP 状态码
        response.raise_for_status()
        # 返回 JSON 数据
        return response.json()
    except httpx.HTTPError as e:
        raise RuntimeError(f"POST request failed: {e}") from e

def extract_title(data: dict) -> str:
    # 检查输入类型
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    if "title" not in data:
        return "Unknown"
    return data["title"]

