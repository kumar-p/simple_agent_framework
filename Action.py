from typing import Any, Dict


class Action:
    def __init__(
        self,
        name: str,
        function: callable,
        description: str,
        parameters: Dict,
        terminal: bool = False,
    ):
        self.name = name
        self.function = function
        self.description = description
        self.parameters = parameters
        self.terminal = terminal

    def execute(self, **args) -> Any:
        """Exxecute the action's function"""
        return self.function(**args)
