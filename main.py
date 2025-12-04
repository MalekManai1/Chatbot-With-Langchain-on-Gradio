import os
import gradio as gr
import getpass
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def initialize_api_key():
    if "GEMINI_API_KEY" not in os.environ:
        os.environ["GEMINI_API_KEY"] = getpass.getpass("Enter your Gemini API key: ")

class ChatbotWithRole:
    def __init__(self, llm, system_message=''):
        self.llm = llm
        self.system_message = system_message
        self.chat_conversation = []

    def chat(self, prompt, temperature=0.3, top_p=0.95, top_k=40):
        # Create a new LLM with the current parameters
        llm_with_params = ChatGoogleGenerativeAI(
            model="gemini-2.5-pro",
            temperature=temperature,
            top_p=top_p,
            top_k=int(top_k),
        )
        
        # Create the prompt template with the current system message
        chat_conversation_template = ChatPromptTemplate.from_messages([
            ('system', self.system_message),
            ('user', '{chat_conversation}')
        ])
        
        # Create chain with the updated LLM
        chat_chain = chat_conversation_template | llm_with_params | StrOutputParser()
        
        # Append the prompt as a user message to chat conversation.
        self.chat_conversation.append(('user', prompt))
        
        # Convert tuples to proper format for LangChain (user -> human)
        formatted_conversation = []
        for role, content in self.chat_conversation:
            if role == 'user':
                formatted_conversation.append(('user', content))
            else:
                formatted_conversation.append((role, content))
        
        response = chat_chain.invoke({'chat_conversation': formatted_conversation})
        self.chat_conversation.append(('ai', response))
        return response

    # Clear conversation history.
    def clear(self):
        self.chat_conversation = []


def main():
    initialize_api_key()
    
    chatbot = ChatbotWithRole(
        ChatGoogleGenerativeAI(model="gemini-2.5-pro"),
        system_message="You are a helpful assistant."
    )
    
    current_params = {"system_message": "You are a helpful assistant.", "temperature": 0.3, "top_p": 0.95, "top_k": 40}
    
    def respond(message, history, system_message, temperature, top_p, top_k):
        """Respond to user message with parameters."""
        # Check if any parameter has changed
        if (system_message != current_params["system_message"] or 
            temperature != current_params["temperature"] or 
            top_p != current_params["top_p"] or 
            top_k != current_params["top_k"]):
            # Clear conversation when parameters change
            chatbot.clear()
            # Update current parameters
            current_params["system_message"] = system_message
            current_params["temperature"] = temperature
            current_params["top_p"] = top_p
            current_params["top_k"] = top_k
        
        chatbot.system_message = system_message
        return chatbot.chat(message, temperature=temperature, top_p=top_p, top_k=top_k)
    
    def clear_conversation():
        """Clear the conversation history."""
        chatbot.clear()
        return None
    
    """
    For information on how to customize the ChatInterface, peruse the gradio docs: https://www.gradio.app/docs/chatinterface
    """
    chat_interface = gr.ChatInterface(
        respond,
        additional_inputs=[
            gr.Textbox(value="You are a helpful assistant.", label="System message"),
            gr.Slider(minimum=0.1, maximum=1.0, value=0.3, step=0.1, label="Temperature"),
            gr.Slider(
                minimum=0.1,
                maximum=1.0,
                value=0.95,
                step=0.05,
                label="Top-p (nucleus sampling)",
            ),
            gr.Slider(
                minimum=1,
                maximum=100,
                value=40,
                step=1,
                label="Top-k",
            ),
        ],
    )

    with gr.Blocks() as demo:
        gr.Markdown("# Chatbot with Role using Gemini LLM")
        
        clear_btn = gr.Button("Clear Conversation", variant="secondary")
        
        chat_interface.render()
        
        clear_btn.click(
            fn=clear_conversation,
            inputs=[],
            outputs=[]
        )

    demo.launch()


if __name__ == "__main__":
    main()
