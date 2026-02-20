from mcp.server.fastmcp import FastMCP


class Calculator:
    def __init__(self):
        self.mcp = FastMCP("calculator")
        pass

    @self.mcp.tool()
    def add(self, a: int, b: int) -> int:
        """Add two numbers"""
        return a+b

    @self.mcp.prompt()
    def prompt(self) -> str:
        return """"""

    @self.mcp.resource("config://app")
    def config(self) -> str:
        """Static configuration data"""
        return """"""

if __name__ == "__main__":
    Calculator().mcp.run(transport="stdio")