"""
version_command.py
Define the VersionCommand class, which returns server version information.
"""
from command import Command
from typing import List

class VersionCommand(Command):
  """
  Command that returns the server version's information
  Methods
  execute(args:List[str])->str
    Returns information which contains version.
  """
  def execute(self, args: List[str]) -> str:
    """
    Ignores arguments, returns version information.
    Returns
    str
      The version string.
    """
    return "SmartTV server v1.0"
  
if __name__=="__main__":
  cmd=VersionCommand()
  print(cmd.execute(["version"]))