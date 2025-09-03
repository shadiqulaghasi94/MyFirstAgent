from langchain_core.tools import Tool
from langchain_experimental.utilities import PythonREPL

### Create a simple calculator tool
python_repl = PythonREPL() # Initialize the Python REPL utility. This allows us to execute Python code dynamically.

# Define a safe wrapper function for executing Python code with error handling
def safe_python_execute(code: str) -> str:
    """Executes a string of Python code with error handling."""
    try:
        return python_repl.run(code)
    except Exception as e:
        return f"Error executing Python code: {str(e)}"

# Create a Tool using the Tool class
# This wraps the Python REPL functionality as a tool that can be used by agents
python_calculator = Tool(
    name="Python Calculator",
    func=safe_python_execute,
    description="Useful for when you need to perform calculations or execute Python code. Input should be valid Python code."
)


### Create a text formatting tool
def format_text(text: str) -> str:
    """Format text to uppercase, lowercase, or title case.
    Input should be in format: [format_type]: [text]
    where format_type is uppercase, lowercase, or titlecase.
    
    Examples:
    - uppercase: hello world -> HELLO WORLD
    - lowercase: HELLO WORLD -> hello world 
    - titlecase: hello world -> Hello World
    """
    try:
        # Handle the case where the entire string is passed
        if ":" in text:
            format_type, content = text.split(":", 1)
            format_type = format_type.strip().lower()
            content = content.strip()
        else:
            # If no colon, assume they want titlecase
            return f"Missing format. Example: titlecase: {text} -> {text.title()}"
            
        if format_type == "uppercase":
            return content.upper()
        elif format_type == "lowercase":
            return content.lower()
        elif format_type == "titlecase":
            return content.title()
        else:
            return f"Unknown format {format_type}. Use: uppercase, lowercase, or titlecase"
            
    except Exception as e:
        return f"Error formatting text: {str(e)}"


### Create a toolkit of Tool objects
tools = [
    Tool(
        name="calculator",
        func=python_calculator,
        description="Useful for performing simple math calculations"
    ),
    Tool(
        name="format_text",
        func=format_text,
        description="Useful for formatting text to uppercase, lowercase, or titlecase"
    )
]