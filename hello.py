"""Simple hello world for session sync testing."""

def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to the sync test."

if __name__ == "__main__":
    print(greet("World"))
