"""
tv_on_command.py
Command to turn the SmartTV on.
"""
from command import Command
from typing import List
from smarttv import SmartTV

class TVOnCommand(Command):
  def __init__(self, tv: SmartTV):
    self.tv = tv

  def execute(self, args: List[str]) -> tuple[str, str]:
    # ignores args
    response = self.tv.turn_on()
    if response == "TV turned on.":
      return response, "A user has turned on the TV"
    return response, ""  # Empty broadcast if TV was already on

if __name__=="__main__":
  from smarttv import SmartTV
  cmd = TVOnCommand(SmartTV())
  print(cmd.execute([]))
