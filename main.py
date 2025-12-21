from lsp import lsp
import sys
import re
import logging
import json
import os
logger = logging.getLogger(__name__)

if __name__ == "__main__":
  logging.basicConfig(format="{asctime} - {levelname} - {filename}:{funcName}:{lineno} {message}",
                      style="{", # for the format
                      filename=os.path.dirname(os.path.realpath(__file__))+"/main.log",
                      level=logging.INFO,
                      filemode="w")
  protocol = lsp.Protocol(logger)
  HEADER_PATTERN = re.compile(r"^Content-Length: (\d+)\r\n$")
  content_length = 0
  logger.info("starting loop")
  while True:
    header = sys.stdin.readline()
    if not header:
      break
    match = HEADER_PATTERN.fullmatch(header)
    if match:
      content_length = int(match.group(1))
      # found content length

    # TODO do this much better way
    if content_length and not header.strip():
      body = sys.stdin.read(content_length)
      if not body:
        break
      try:
        message = json.loads(body)
        #protocol.handle_message(message)
        protocol.handle_message(message)
      except Exception as exc:
        logger.error("Unable to handle message: " + body)
      finally:
        content_length = 0
