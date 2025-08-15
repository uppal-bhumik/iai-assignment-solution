# Our final, definitive script to directly test the agent
import os
import uuid 
from dotenv import load_dotenv

print("--- Loading environment variables ---")
load_dotenv()

# We need to manually set this for the Zep Memory to work
os.environ["ZEP_API_URL"] = "http://localhost:8000"

# Import all necessary models and typings
from models.agent import AgentModel
from models.agent_config import AgentConfigModel
from models.chat_message import ChatMessage
from models.team_agent import TeamAgentModel
from models.chat import ChatModel
from models.team import TeamModel
from typings.agent import AgentWithConfigsOutput, AgentOutput, ConfigsOutput # <-- We need this one

# Import the agent class we modified
from agents.agent_simulations.agent.dialogue_agent_with_tools import DialogueAgentWithTools
from langchain.schema import SystemMessage

print("--- Starting our custom test ---")

# Step 1: Create the raw database-style object with VALID UUIDs
agent_model = AgentModel(
    id=str(uuid.uuid4()), 
    account_id=str(uuid.uuid4()), 
    name="Test Agent", 
    is_public=True, 
    is_template=False, 
    is_deleted=False, 
    role="Test Role", 
    description="A test agent"
)
   
# Step 2: Convert it into the Pydantic AgentOutput object
agent_output = AgentOutput.from_orm(agent_model)

# Step 3: Create a valid ConfigsOutput object with required fields
configs_output = ConfigsOutput(
    goals=["Test goal"],
    constraints=["Test constraint"],
    tools=[],
    datasources=[],
    temperature=0.5,
    instructions=["Test instruction"]
)

# Step 4: Create the final config object. 
agent_with_configs = AgentWithConfigsOutput(agent=agent_output, configs=configs_output, system_message="You are a helpful assistant.")
system_message = SystemMessage(content="You are a helpful assistant.")

try:
    # Create an instance of our agent class
    print("--- Creating DialogueAgentWithTools instance ---")
    agent_instance = DialogueAgentWithTools(
        name="Test Agent",
        agent_with_configs=agent_with_configs,
        system_message=system_message,
        model=None, 
        tools=[],
        session_id="test_session_123",
        sender_name="User"
    )

    # AFTER
    test_prompt = "Hello, is this working?"
    print(f"--- Sending prompt: '{test_prompt}' ---")
    result = agent_instance.send(user_prompt=test_prompt) # PASS PROMPT HERE

    # Print the final result
    print("\n--- AGENT RESULT ---")
    print(result)
    print("--- TEST FINISHED SUCCESSFULLY ---")

except Exception as e:
    print("\n--- AN ERROR OCCURRED ---")
    import traceback
    traceback.print_exc()