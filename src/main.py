#!/usr/bin/env python3
"""
Main module for the learning project.

This is where your main application logic would go.
"""

def greet(name="World"):
    """Greet someone with a friendly message."""
    return f"Hello, {name}!"

def add_numbers(a, b):
    """Add two numbers together."""
    return a + b

def main():
    """Main function - entry point of the application."""
    print("Welcome to my learning project!")
    print(greet("Git and GitHub"))
    print(f"Testing math: 2 + 3 = {add_numbers(2, 3)}")

    # Add some interactive elements for learning
    print("\nThis project is perfect for learning:")
    features = [
        "Git version control",
        "GitHub repositories", 
        "Python project structure",
        "Unit testing",
        "Documentation"
    ]

    for i, feature in enumerate(features, 1):
        print(f"{i}. {feature}")

if __name__ == "__main__":
    main()
