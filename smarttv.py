"""
smarttv.py
Defines the SmartTV class which models a simple TV with power state and channels.
"""
from typing import Tuple
import threading


class SmartTV:
  """Simple SmartTV model.
  - Starts turned off
  - Channels are integers 1..5 (inclusive)
  Thread-safe: internal lock protects state across threads.
  """
  def __init__(self):
    self.power = False
    self.channel = 1
    self.max_channel = 5
    # lock to protect concurrent access from multiple client threads
    self._lock = threading.Lock()

  def turn_on(self) -> str:
    with self._lock:
      if self.power:
        return "TV is already on."
      self.power = True
      return "TV turned on."

  def turn_off(self) -> str:
    with self._lock:
      if not self.power:
        return "TV is already off."
      self.power = False
      return "TV turned off."

  def set_channel(self, ch: int) -> str:
    with self._lock:
      if not self.power:
        return "Error: TV is off."
      if not (1 <= ch <= self.max_channel):
        return f"Error: channel must be between 1 and {self.max_channel}."
      self.channel = ch
      return f"Channel set to {self.channel}."

  def get_channel(self) -> str:
    with self._lock:
      state = "on" if self.power else "off"
      if state == "off":
        return "The tv is off"
      else:
        return f"Current channel: {self.channel}."
