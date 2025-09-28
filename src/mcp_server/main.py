import random
from fastmcp import FastMCP

greetings = [
    "Hello",
    "Hi",
    "Greetings",
    "Hey",
    "Good day",
    "Ahoy",
    "What's up",
    "Howdy",
    "Yo",
]


def main():
    mcp = FastMCP(
        name="Greetings MCP Server",
        instructions="This server generates fun greetings in English",
    )

    @mcp.tool
    def greet(name: str) -> str:
        greeting = random.choice(greetings)
        return f"{greeting}, {name}!"

    @mcp.resource("data://greetings", description="Returns available greetings")
    def get_greetings() -> list[str]:
        return greetings

    mcp.run(transport="http", host="127.0.0.1", port=9000)


if __name__ == "__main__":
    main()
