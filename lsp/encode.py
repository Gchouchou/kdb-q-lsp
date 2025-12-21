import json
from typing import Dict

def encode(msg: Dict) -> str:
  """Transform msg into jsonrpc string with header"""
  content = json.dumps(msg)
  return f"Content-Length: {len(content)}\r\n\r\n{content}"

def decode(msg: str) -> Dict:
  """Try to decode jsonrpc msg header"""
  splits = msg.split("\r\n\r\n", 2)
  if len(splits) < 2:
    raise ValueError(f"Cannot split message with \\r\\n\\r\\n: {msg}")
  msg_len = int(splits[0][len("Content-Length: "):])
  decoded = json.loads(splits[1][:msg_len])
  return decoded

if __name__ == "__main__":
  print(encode({"a":1}))
  print(decode("Content-Length: 11\r\n\r\n{\"a\": true}"))
