
import math

from mcp.server.mcpserver import MCPServer


# Create an MCP server
mcp = MCPServer("Math MCP Server")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers and return their sum."""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide the first number by the second."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


@mcp.tool()
def square(a: float) -> float:
    """Calculate the square of a number."""
    return a ** 2


@mcp.tool()
def sqrt(a: float) -> float:
    """Calculate the square root of a non-negative number."""
    if a < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return math.sqrt(a)


# Start the MCP server
if __name__ == "__main__":
    mcp.run()
