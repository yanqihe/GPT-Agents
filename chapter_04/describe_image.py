import base64
import os
import requests

def describe_image(image_path: str) -> str:
    """
    Use this tool to inspect and describe the contents of an image file to check for text spelling or objects.

    Args:
        image_path (str): The local file path to the image (e.g. a PNG or JPEG file).

    Returns:
        str: Description of the image provided by the model.
    """
    # 修复可能存在的环境变量名称不一致问题
    api_key = os.environ.get('OPENAI_API_KEY') or os.environ.get('OPEN_API_KEY')
    base_url = os.environ.get('OPENAI_BASE_URL', 'https://api.openai.com/v1')

    if not api_key:
        return "Error: OpenAI API key not found in environment variables."

    def encode_image(path: str) -> str:
        with open(path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")

    try:
        base64_image = encode_image(image_path)
    except Exception as e:
        return f"Error loading image path {image_path}: {str(e)}"

    headers = {
        "Content-Type": "application/json", 
        "Authorization": f"Bearer {api_key}"
    }

    payload = {
        "model": "gpt-4o-mini",  # 建议使用 mini 或 turbo 
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "What’s in this image? Please carefully check if any words are misspelled."},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"},
                    },
                ],
            }
        ],
        "max_tokens": 300,
    }

    try:
        response = requests.post(f"{base_url}/chat/completions", headers=headers, json=payload)
        if response.status_code != 200:
            return f"API Error: {response.text}"
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Request failed: {str(e)}"