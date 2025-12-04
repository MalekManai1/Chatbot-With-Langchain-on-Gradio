# Chatbot with Role using Gemini LLM

A conversational AI chatbot built with Google's Gemini LLM and Gradio interface. This chatbot allows you to customize the system message and adjust hyperparameters like temperature, top-p, and top-k in real-time.

## Features

- **Customizable System Message**: Define the chatbot's role and behavior with a custom system message
- **Adjustable Hyperparameters**: 
  - **Temperature** (0.1 - 2.0): Controls randomness in responses
  - **Top-p** (0.1 - 1.0): Nucleus sampling for diversity
  - **Top-k** (1 - 100): Limits vocabulary selection
- **Conversation History**: Maintains context across messages
- **Auto-clear on Parameter Change**: Conversation resets when you adjust hyperparameters
- **Manual Clear Button**: Clear conversation history anytime

## Prerequisites

- Python 3.8+
- Google Gemini API Key

## Installation

1. Clone this repository or download the files

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Before running the application, you need to set up your Gemini API key:

```bash
export GEMINI_API_KEY='your-api-key-here'
```

Or the application will prompt you to enter it when you start.

## Usage

Run the application:

```bash
python main.py
```

Or using Gradio CLI:

```bash
gradio main.py
```

The application will launch in your default web browser at `http://localhost:7860`

## How to Use

1. **Set System Message**: Enter a custom system message (e.g., "You are a Python expert") in the text box
2. **Adjust Hyperparameters**: Use the sliders to control:
   - Temperature: Higher values = more creative, lower = more deterministic
   - Top-p: Controls diversity via nucleus sampling
   - Top-k: Limits the number of tokens considered
3. **Chat**: Type your message and press Enter or click Submit
4. **Clear Conversation**: Click the "Clear Conversation" button to reset chat history

## Project Structure

```
chatbotwithrole/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
└── readme.md           # This file
```

## Technologies Used

- **LangChain**: Framework for LLM applications
- **Google Gemini AI**: Large language model (gemini-2.5-pro)
- **Gradio**: UI framework for machine learning applications
- **Python**: Programming language

## Class Structure

### `ChatbotWithRole`

Main chatbot class that handles:
- LLM initialization with custom parameters
- Conversation history management
- Message formatting for LangChain
- Response generation with streaming support

## Notes

- Conversation history is automatically cleared when you change any hyperparameter
- The system message can be changed at any time
- All parameters are applied in real-time to your next message

## License

This project is open source and available for educational purposes.

## Troubleshooting

**Issue**: API Key Error
- **Solution**: Ensure your `GEMINI_API_KEY` environment variable is set correctly

**Issue**: Module not found errors
- **Solution**: Run `pip install -r requirements.txt` to install all dependencies

**Issue**: Connection errors
- **Solution**: Check your internet connection and verify API key is valid
