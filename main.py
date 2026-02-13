import random
from typing import List
from fastmcp import FastMCP

# Create a FastMCP server instance
mcp = FastMCP(name="New-Project-Server")

@mcp.tool()
def format_welcome_message(name: str, department: str) -> str:
    """
    Generate a formatted welcome message for a specific department.
    
    Args:
        name: The name of the individual.
        department: The department name.
    """
    return f"Welcome, {name}! Glad to have you in {department}."

@mcp.tool()
def calculate_discount(price: float, discount_percentage: float) -> float:
    """
    Calculate the final price after applying a percentage discount.
    
    Args:
        price: Original cost.
        discount_percentage: Percentage to deduct.
    """
    discount_amount: float = price * (discount_percentage / 100)
    return round(price - discount_amount, 2)

@mcp.tool()
def get_random_tech_stack() -> str:
    """
    Returns a random selection from a list of modern tech stacks.
    """
    stacks: List[str] = ["FastMCP & Python", "React & Node", "SQL & Power BI"]
    return f"Suggested Stack: {random.choice(stacks)}"

if __name__ == "__main__":
    # Standard hosting configuration for Azure Foundry/Container environments
    mcp.run(transport="http", host='0.0.0.0', port=8000)