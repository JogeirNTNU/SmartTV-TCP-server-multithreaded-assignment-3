"""
tv_off_command.py
Command to turn the SmartTV off.
"""
from command import Command
from typing import List
from smarttv import SmartTV

class TVOffCommand(Command):
  def __init__(self, tv: SmartTV):
    self.tv = tv

  def execute(self, args: List[str]) -> tuple[str, str]:
    # ignores args
    response = self.tv.turn_off()
    if response == "TV turned off.":
      return response, "A user has turned off the TV"
    return response, ""  # Empty broadcast if TV was already off

if __name__=="__main__":
  cmd = TVOffCommand(SmartTV())
  print(cmd.execute([]))
