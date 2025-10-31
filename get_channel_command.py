"""
get_channel_command.py
Command to retrieve the current SmartTV channel.
Usage: getchannel
"""
from command import Command
from typing import List
from smarttv import SmartTV

class GetChannelCommand(Command):
  def __init__(self, tv: SmartTV):
    self.tv = tv

  def execute(self, args: List[str]) -> str:
    # ignores args
    return self.tv.get_channel()

if __name__=="__main__":
  from smarttv import SmartTV
  tv = SmartTV()
  cmd = GetChannelCommand(tv)
  print(cmd.execute([]))
