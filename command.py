"""
command.py
Defines the abstract Command base class.
All command implementations must inherit from this class.
"""
from abc import ABC, abstractmethod
from typing import List

class Command(ABC):
  """
  Abstract base class for all server commands.
  Methods
  execute(args:List[str])->str
  Executes the command with the given arguments.
  """

  @abstractmethod
  def execute(self, args:List[str])->str:
    """
    Execute the command with provided arguments.
    Parameters
    args:List[str]
      List of arguments passed to the command.
    Returns
    str
      The response message after executing the command.
    """
    pass