from typing import List, Optional

from langchain.agents import AgentType, initialize_agent
from langchain.schema import AIMessage, SystemMessage
from langchain.memory import ConversationBufferMemory # <-- ADD THIS IMPORT
from xagent_wrapper import XAgentWrapper
from agents.agent_simulations.agent.dialogue_agent import DialogueAgent
from agents.conversational.output_parser import ConvoOutputParser
from config import Config
from memory.zep.zep_memory import ZepMemory
from services.run_log import RunLogsManager
from typings.agent import AgentWithConfigsOutput


class DialogueAgentWithTools(DialogueAgent):
    def __init__(
        self,
        name: str,
        agent_with_configs: AgentWithConfigsOutput,
        system_message: SystemMessage,
        model: any,
        tools: List[any],
        session_id: str,
        sender_name: str,
        is_memory: bool = False,
        run_logs_manager: Optional[RunLogsManager] = None,
        **tool_kwargs,
    ) -> None:
        super().__init__(name, agent_with_configs, system_message, None)
        self.tools = tools
        self.session_id = session_id
        self.sender_name = sender_name
        self.is_memory = is_memory
        self.run_logs_manager = run_logs_manager

    def send(self, user_prompt: str) -> str:
        """
        Applies the chatmodel to the message history
        and returns the message string
        """

        # COMMENT OUT THE ZEP MEMORY
        # memory = ZepMemory(
        #     session_id=self.session_id,
        #     url=Config.ZEP_API_URL,
        #     api_key=Config.ZEP_API_KEY,
        #     memory_key="chat_history",
        #     return_messages=True,
        # )
        
        # USE THE SIMPLE BUILT-IN MEMORY INSTEAD
        memory = ConversationBufferMemory(
             memory_key="chat_history", return_messages=True
        )


        # memory.human_name = self.sender_name
        # memory.ai_name = self.agent_with_configs.agent.name
        # memory.auto_save = False

        # NEW XAGENT WRAPPER
        agent = XAgentWrapper()

        # Use the prompt passed in as an argument
        prompt = user_prompt

        # Execute the agent and get the result
        res = agent.run(input=prompt)

        # Extract the text output from our wrapper's dictionary response
        output_text = res["output"]

        return output_text