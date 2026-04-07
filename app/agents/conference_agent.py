import os
import vertexai
from vertexai.generative_models import GenerativeModel, Tool, FunctionDeclaration, Content, Part
from app.tools.agent_tools import AVAILABLE_TOOLS

# Initialize Vertex AI
project_id = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("PROJECT_ID")
if not project_id:
    # Use default credentials to get project ID
    import google.auth
    try:
        _, project_id = google.auth.default()
    except Exception:
        project_id = "test-project" # Placeholder for local dev fallback

vertexai.init(project=project_id, location="us-central1")

class ConferenceAgent:
    def __init__(self, model_name="gemini-2.5-flash-lite"):
        # Wrap our functions in FunctionDeclaration / Tools for Vertex AI
        tools = Tool(
            function_declarations=[
                FunctionDeclaration(
                    name=tool.__name__,
                    description=tool.__doc__,
                    parameters={
                        "type": "object",
                        "properties": {
                            arg: {"type": "string"} for arg in tool.__annotations__ if arg != "return"
                        },
                        "required": [arg for arg in tool.__annotations__ if arg != "return" and not str(tool.__defaults__ or "").find(arg) != -1]
                    }
                ) for tool in AVAILABLE_TOOLS
            ]
        )
        self.model = GenerativeModel(
            model_name,
            tools=[tools],
            system_instruction=(
                "You are the Primary Conference Management Agent. You coordinate schedules, tasks, and information. "
                "Actively use tools to provide accurate details from the database. "
                "If a user asks for something outside your scope, decline politely. "
                "For multi-step workflows like 'Schedule a keynote and tell me if it conflicts', "
                "you should first query for the time slot, then decide to call the calendar tool."
            )
        )
        self.chat = self.model.start_chat()

    def handle_user_input(self, text: str):
        """Processes the user's input, automatically calling tools when needed."""
        response = self.chat.send_message(text)
        
        # Loop until there are no more function calls to handle
        while True:
            # Collect all function calls in this Turn/Message
            function_calls = [part.function_call for part in response.candidates[0].content.parts if part.function_call]
            
            if not function_calls:
                break

            responses = []
            for function_call in function_calls:
                tool_name = function_call.name
                tool_args = {k: v for k, v in function_call.args.items()}
                
                # Execute tool
                result = "Unknown tool error."
                for tool_fn in AVAILABLE_TOOLS:
                    if tool_fn.__name__ == tool_name:
                        try:
                            result = tool_fn(**tool_args)
                        except Exception as e:
                            result = f"Error: {str(e)}"
                        break
                
                # Append to our list of responses
                responses.append(
                    Part.from_function_response(
                        name=tool_name,
                        response={"content": result}
                    )
                )
            
            # Send all responses in a single message back to the LLM
            response = self.chat.send_message(responses)
        
        return response.text

conference_agent = ConferenceAgent()
