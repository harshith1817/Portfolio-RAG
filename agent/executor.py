from agent.registry import ToolRegistry


class Executor:

    def __init__(self):

        self.registry = ToolRegistry()

    def execute(self, plan: dict):

        contexts = []

        for step in plan["plan"]:

            tool = self.registry.get_tool(
                step["tool"]
            )

            if tool is None:
                continue

            action = getattr(
                tool,
                step["action"],
                None
            )

            if action is None:
                continue

            result = action(
                **step["parameters"]
            )

            contexts.append({
                "tool": step["tool"],
                "action": step["action"],
                "result": result
            })

        return contexts