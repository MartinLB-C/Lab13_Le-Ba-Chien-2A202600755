import os, requests
url = 'https://opencode.ai/zen/go/v1/chat/completions'
headers = {'Authorization': 'Bearer sk-wJImtaNHcIOws3RR1z0rZefhrE8Ey9QY9u6MEYLiuJ1TEWVkIHOc22NKKVEIiI8T'}
for m in ['gpt-4o', 'gpt-4o-mini', 'claude-3-5-sonnet-20240620', 'deepseek-v4-flash', 'qwen-max', 'local', 'gpt-4']:
    try:
        res = requests.post(url, headers=headers, json={'model': m, 'messages': [{'role': 'user', 'content': 'hi'}], 'max_tokens': 5})
        print(f"{m}: {res.status_code}")
    except Exception as e:
        print(f"{m}: Error {e}")
