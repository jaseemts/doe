import sys
import json

def main():
    if len(sys.argv) < 2:
        name = "World"
    else:
        name = sys.argv[1]
    
    greeting = f"Hello, {name}! This is the Execution Layer (Layer 3) speaking."
    
    result = {
        "status": "success",
        "greeting": greeting
    }
    
    print(json.dumps(result))

if __name__ == "__main__":
    main()
