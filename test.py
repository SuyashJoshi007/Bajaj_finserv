import requests

url = "http://localhost:8000/bfhl"
payload = {
  "data": ["2","a","y","4","&","-","*","5","92","b"]
}

resp = requests.post(url, json=payload)
print(resp.json())
