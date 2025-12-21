from .message import *
import logging
from typing import Dict
import sys

class Protocol:
  def __init__(self, logger: logging.Logger, out = sys.stdout) -> None:
    self.initialized = False
    self.logger = logger
    self.out = out

  def init(self, request: Request) -> Response:
    # send InitializeResult
    params = request.params
    self.logger.info(f"Language Server Initialized: {params}")
    # TODO make this its own separate file
    return Response(request.id, {
      "capabilities" : {
        # "textDocumentSync" : 1 # full updates
      },
      "serverInfo": {
        "name" : "kdb-q-lsp",
        "version" : "0.0.1"
      }
    })

  def send_response(self, response: Response) -> None:
    content = response.serialize()
    self.out.write(f"Content-Length: {len(content)}\r\n\r\n{content}")
    self.out.flush()

  def handle_message(self, msg: Dict) -> None:
    request = convert_msg(msg)
    # do not handle notifications yet (except maybe the exit notification)
    if isinstance(request, Notification):
      return
    elif isinstance(request, Request):
      if not self.initialized and request.method != "initialize":
        # return not initialized
        self.logger.error("Received Request Before Initialization")
        self.send_response(
          Response(request.id, ResponseError(-32002, "Server Not Yet Initialized"))
        )
        return
      match request.method:
        case "initialize":
          self.send_response(self.init(request))
        case _:
          NotImplementedError(f"method {request.method} not yet implemented")
