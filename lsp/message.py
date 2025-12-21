from typing import List
from typing import Dict
import json

class Request:
  jsonrpc = "2.0"
  def __init__(self, id: int | str, method: str, params: List | Dict | None) -> None:
    self.id = id
    self.method = method
    self.params = params

class ResponseError:
  def __init__(self, code: int, message: str) -> None:
    self.code = code
    self.message = message
  def serialize(self) -> Dict:
    return {"code": self.code, "message": self.message}

class Response:
  jsonrpc = "2.0"
  def __init__(self, id: int | str, data: str | int | bool | Dict | None | ResponseError) -> None:
    self.id = id
    self.data = data
  def serialize(self) -> str:
    response = {
      "jsonrpc": self.jsonrpc,
      "id": self.id,
    }
    if not isinstance(self.data, ResponseError):
      response["result"] = self.data
    elif isinstance(self.data, ResponseError):
      response["error"] =  self.data.serialize()
    else:
      ValueError("Could not serialize Response data " + str(self.data))
    return json.dumps(response)

class Notification:
  jsonrpc = "2.0"
  def __init__(self, method: str, params: List | Dict | None):
    self.method = method
    self.params = params

def convert_msg(msg: Dict) -> Request | Notification:
  if msg["jsonrpc"] != "2.0":
    raise ValueError("not valid rpc message")
  if msg["id"]:
    return Request(msg["id"], msg["method"], msg["params"])
  else:
    return Notification(msg["method"], msg["params"])
