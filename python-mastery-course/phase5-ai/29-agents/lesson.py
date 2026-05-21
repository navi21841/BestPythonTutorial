# ============================================================
# TOPIC 29: AI AGENT BASICS
# ============================================================
# AI Agents are programs that use AI to make decisions and
# take actions. They combine LLMs with tools to accomplish tasks.
# ============================================================

# ------------------------------------------------------------
# 29.1 WHAT ARE AI AGENTS?
# ------------------------------------------------------------
# An AI Agent has:
# 1. An LLM (brain) — makes decisions
# 2. Tools — actions it can take
# 3. Memory — context from past interactions
# 4. Goals — what it's trying to accomplish
#
# Flow:
# User Request → Agent thinks → Agent uses tool → Agent gets result → Repeat

# ------------------------------------------------------------
# 29.2 SIMPLE AGENT FRAMEWORK
# ------------------------------------------------------------

class SimpleAgent:
    """A simple AI agent that can use tools."""

    def __init__(self, model="llama3"):
        self.model = model
        self.tools = {}
        self.history = []

    def register_tool(self, name, func, description):
        """Register a tool the agent can use."""
        self.tools[name] = {
            "func": func,
            "description": description
        }

    def get_tools_prompt(self):
        """Generate prompt describing available tools."""
        if not self.tools:
            return "No tools available."

        lines = ["Available tools:"]
        for name, tool in self.tools.items():
            lines.append(f"- {name}: {tool['description']}")
        return "\n".join(lines)

    def think(self, user_input):
        """Use LLM to decide what action to take."""
        try:
            from ollama import chat

            tools_prompt = self.get_tools_prompt()
            system_prompt = f"""You are an AI assistant with access to tools.
{tools_prompt}

To use a tool, respond with:
TOOL: tool_name
ARGS: arguments

If no tool is needed, respond normally."""

            messages = [
                {"role": "system", "content": system_prompt},
                *self.history,
                {"role": "user", "content": user_input}
            ]

            response = chat(model=self.model, messages=messages)
            return response['message']['content']

        except ImportError:
            return "Ollama not installed. Install with: pip install ollama"

    def execute_tool(self, tool_name, args):
        """Execute a registered tool."""
        if tool_name not in self.tools:
            return f"Unknown tool: {tool_name}"

        try:
            result = self.tools[tool_name]["func"](args)
            return str(result)
        except Exception as e:
            return f"Error: {e}"

    def run(self, user_input):
        """Process a user request."""
        # Get AI response:
        response = self.think(user_input)

        # Check if AI wants to use a tool:
        if "TOOL:" in response:
            lines = response.split("\n")
            for line in lines:
                if line.startswith("TOOL:"):
                    tool_name = line.split(":")[1].strip()
                elif line.startswith("ARGS:"):
                    args = line.split(":")[1].strip()
                    result = self.execute_tool(tool_name, args)
                    return result

        return response

# ------------------------------------------------------------
# 29.3 EXAMPLE TOOLS
# ------------------------------------------------------------

import os
import subprocess
from pathlib import Path
from datetime import datetime

def tool_list_files(args):
    """List files in a directory."""
    path = args if args else "."
    files = list(Path(path).iterdir())
    return "\n".join([f"{'[DIR]' if f.is_dir() else '[FILE]'} {f.name}" for f in files])

def tool_read_file(args):
    """Read a file's contents."""
    try:
        return Path(args).read_text()[:1000]
    except Exception as e:
        return f"Error: {e}"

def tool_run_command(args):
    """Run a terminal command."""
    try:
        result = subprocess.run(args, shell=True, capture_output=True, text=True, timeout=10)
        return result.stdout or result.stderr
    except Exception as e:
        return f"Error: {e}"

def tool_get_time(args):
    """Get current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ------------------------------------------------------------
# 29.4 CREATING AN AGENT
# ------------------------------------------------------------

def create_file_agent():
    """Create an agent for file operations."""
    agent = SimpleAgent()
    agent.register_tool("list_files", tool_list_files, "List files in a directory")
    agent.register_tool("read_file", tool_read_file, "Read a file's contents")
    agent.register_tool("run_command", tool_run_command, "Run a terminal command")
    agent.register_tool("get_time", tool_get_time, "Get current date and time")
    return agent

# Usage:
# agent = create_file_agent()
# response = agent.run("What files are in the current directory?")
# print(response)

# ------------------------------------------------------------
# 29.5 TOOL CALLING PATTERN
# ------------------------------------------------------------

# Modern LLMs support "tool calling" natively:
"""
from ollama import chat

# Define tools:
tools = [
    {
        'type': 'function',
        'function': {
            'name': 'get_weather',
            'description': 'Get the current weather for a location',
            'parameters': {
                'type': 'object',
                'properties': {
                    'location': {
                        'type': 'string',
                        'description': 'City name',
                    },
                },
                'required': ['location'],
            },
        },
    },
]

def get_weather(location):
    # In real app, call weather API
    return f"Weather in {location}: 72°F, Sunny"

# Chat with tool:
response = chat(
    model='llama3',
    messages=[{'role': 'user', 'content': 'What is the weather in NYC?'}],
    tools=tools,
)

# Check if model wants to call a tool:
if response.message.tool_calls:
    for tool in response.message.tool_calls:
        if tool.function.name == 'get_weather':
            result = get_weather(**tool.function.arguments)
            print(result)
"""

# ------------------------------------------------------------
# 29.6 AUTOMATION WORKFLOWS
# ------------------------------------------------------------

class Workflow:
    """Define a sequence of steps."""

    def __init__(self, name):
        self.name = name
        self.steps = []

    def add_step(self, name, func, **kwargs):
        self.steps.append({"name": name, "func": func, "kwargs": kwargs})
        return self

    def run(self, context=None):
        if context is None:
            context = {}

        print(f"Running workflow: {self.name}")
        for step in self.steps:
            print(f"  Step: {step['name']}")
            try:
                result = step["func"](**step["kwargs"], context=context)
                context[step["name"]] = result
                print(f"    Result: {result}")
            except Exception as e:
                print(f"    Error: {e}")
                return context

        return context

# Example workflow:
def step_gather_info(context):
    """Gather project information."""
    return {"project": "MyProject", "version": "1.0"}

def step_run_tests(context):
    """Run project tests."""
    return "All tests passed"

def step_build(context):
    """Build the project."""
    return "Build successful"

def step_deploy(context):
    """Deploy the project."""
    return "Deployed successfully"

# Create and run workflow:
# workflow = Workflow("Deploy Pipeline")
# workflow.add_step("gather_info", step_gather_info)
# workflow.add_step("run_tests", step_run_tests)
# workflow.add_step("build", step_build)
# workflow.add_step("deploy", step_deploy)
# result = workflow.run()

# ------------------------------------------------------------
# 29.7 BUILDING YOUR OWN AGENT
# ------------------------------------------------------------

# Steps to build an AI agent:
# 1. Define the agent's purpose
# 2. Choose an LLM (local or API)
# 3. Create tools for the agent to use
# 4. Design the prompt template
# 5. Implement the decision loop
# 6. Add memory/context management
# 7. Test and iterate

# Agent architecture:
#
# ┌─────────────┐
# │  User Input  │
# └──────┬──────┘
#        │
# ┌──────▼──────┐
# │   LLM Brain  │ ← System prompt + tools + memory
# └──────┬──────┘
#        │
# ┌──────▼──────┐
# │  Decision    │ → Use tool? Respond directly?
# └──────┬──────┘
#        │
# ┌──────▼──────┐
# │  Tool Call   │ → Execute tool, get result
# └──────┬──────┘
#        │
# ┌──────▼──────┐
# │   Response   │ → Return to user
# └─────────────┘

# ============================================================
# NEXT STEPS
# ============================================================

# After this course, explore:
# 1. LangChain — Framework for building AI agents
# 2. CrewAI — Multi-agent systems
# 3. AutoGen — Microsoft's agent framework
# 4. Semantic Kernel — Microsoft's AI SDK
# 5. LlamaIndex — Data framework for LLMs
