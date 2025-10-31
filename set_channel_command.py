"""
set_channel_command.py
Command to change the SmartTV channel.
Usage: setchannel <channel>
"""
from command import Command
from typing import List
from smarttv import SmartTV

class SetChannelCommand(Command):
  def __init__(self, tv: SmartTV):
    self.tv = tv

  def execute(self, args: List[str]) -> tuple[str, str]:
    if len(args) != 1:
      return "Error:setchannel requires 1 argument.", ""
    try:
      ch = int(args[0])
    except ValueError:
      return "Error: channel must be an integer.", ""
    
    response = self.tv.set_channel(ch)
    if response.startswith("Channel set to"):
      return response, f"A user has changed the channel to {ch}"
    return response, ""  # Empty broadcast if there was an error

if __name__=="__main__":
  from smarttv import SmartTV
  tv = SmartTV()
  tv.turn_on()
  cmd = SetChannelCommand(tv)
  print(cmd.execute(["3"]))
