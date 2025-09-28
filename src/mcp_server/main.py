import random
from fastmcp import FastMCP

greetings = ["Hello", "Hi", "Greetings", "Hey", "Good day"]


def main():
    mcp = FastMCP(
        name="Greetings MCP Server",
        instructions="This server provides tools for generating fun greetings in English",
    )

    @mcp.tool
    def greet(name: str) -> str:
        greeting = random.choice(greetings)
        return f"{greeting}, {name}!"

    mcp.run(transport="http", host="127.0.0.1", port=9000)


if __name__ == "__main__":
    main()
