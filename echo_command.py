"""
echo_command.py
Defines the EchoCommand class, which echo the input.
"""
from command import Command
from typing import List

class EchoCommand(Command):
  """
  Command that echoes back provided arguments.
  Method
  execute(args:List[str])->str
    Return the arguments.
  """
  def execute(self, args: List[str]) -> str:
    """
    Returns the arguments.
    Parameters
    args:List[str]
      List of words to echo.
    Returns
    str
      The echoed input
    """
    return "".join(args)
  
if __name__=="__main__":
  cmd=EchoCommand()
  print(cmd.execute(["hello", " ", "brotherman"]))