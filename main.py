# arthimentic server
from fastmcp import FastMCP

mcp = FastMCP(
    name = "Arthematic Server",
    version = "2.14.1",
)


def as_number(x):
    if isinstance(x, int) or isinstance(x, float):
        return float(x)
    if isinstance(x, str):
        return float(x.strip())
    else:
        raise ValueError(f" {x} - Value is not a number")


@mcp.tool()
async def add(x: float, y: float) -> float:
    "return the sum of x and y"
    return as_number(x) + as_number(y)


@mcp.tool()
async def subtract(x: float, y: float) -> float:
    "return the difference of x and y"
    return as_number(x) - as_number(y) 


@mcp.tool()
async def multiply(x: float, y: float) -> float:
    "return the product of x and y"
    return as_number(x) * as_number(y)

@mcp.tool()
async def divide(x: float, y: float) -> float:
    "return the quotient of x and y"
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return as_number(x) / as_number(y)

@mcp.tool()
async def power(x: float, y: float) -> float:
    "return the power of x and y"
    return as_number(x) ** as_number(y)

@mcp.tool()
async def square_root(x: float) -> float:
    "return the square root of x"
    return as_number(x) ** 0.5


@mcp.tool()
async def absolute_value(x: float) -> float:
    "return the absolute value of x"
    return abs(as_number(x))


@mcp.tool()
async def factorial(x: int) -> int:
    "return the factorial of x"
    if x < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if x == 0:
        return 1
    return x * factorial(x - 1)


@mcp.tool()
async def modulus(x: float, y: float) -> float:
    "return the modulus of x and y"
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return as_number(x) % as_number(y)

if __name__ == "__main__":
    mcp.run()