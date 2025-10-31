"""
help_command.py
Command to list all available commands and their usage.
"""
from command import Command
from typing import List, Dict

class HelpCommand(Command):
    """
    Command that shows available commands and their usage.
    Methods
    execute(args:List[str])->str
      Returns formatted help text listing all commands.
    """
    def __init__(self, commands: Dict[str, Command]):
      self.commands = commands
      self.usage = {
        'help': '-help - Show this help message',
        'echo': '-echo <text> - Echo back the text',
        'version': '-version - Show server version',
        'tv_on': '-tv_on - Turn the TV on',
        'tv_off': '-tv_off - Turn the TV off',
        'setchannel': '-setchannel <1-5> - Change TV channel',
        'getchannel': '-getchannel - Show TV state and channel',
        'disconnect': '-quit - Disconnect from server'
      }

    def execute(self, args: List[str]) -> str:
        """
        Returns formatted help text showing all commands.
        Parameters
        args:List[str]
            Ignored.
        Returns
        str
            Help text listing all commands.
        """
        response = ["Available commands:\n"]
        # Add all registered commands
        for cmd in sorted(self.commands.keys()):
            if cmd in self.usage:
                response.append(self.usage[cmd])
            else:
                response.append(f"{cmd}")
        
        # Always add disconnect option at the end
        response.append(self.usage['disconnect'])
        return "\n".join(response)

if __name__ == "__main__":
    # Demo with empty commands dict
    cmd = HelpCommand({})
    print(cmd.execute([]))