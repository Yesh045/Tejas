# 🤖 Tejas - AI Desktop Assistant

**Tejas** is a powerful, locally-running AI desktop assistant built in Python, designed as a successor to Jarvis. It leverages **Google Gemini 2.0 Flash-Lite** for intelligent reasoning and command processing, ensuring all operations remain private and offline where possible.

## 🌟 Features

- **Voice Interaction**: Understands natural language voice commands and responds with synthesized speech.
- **App Management**: Open and close desktop applications like Chrome, Notepad, VS Code, and more.
- **Web Search**: Perform quick web searches and get summarized results.
- **Memory System**: Remember and recall notes using a local SQLite database.
- **System Monitoring**: Display real-time CPU, RAM, battery, and internet status.
- **Coding Mode**: Activate a development environment by opening VS Code, terminal, and browser.
- **Modular Architecture**: Easily extensible with skills in the `skills/` directory.
- **Privacy-Focused**: Runs entirely locally with no data sent to external servers (except for Gemini API calls).

## 🛠 Tech Stack

- **Language**: Python 3.x
- **AI Engine**: Google Gemini 2.0 Flash-Lite (via `google-generativeai`)
- **Speech I/O**: `pyttsx3` for text-to-speech, `SpeechRecognition` with `PyAudio` for voice input
- **Automation**: `pyautogui` for GUI interactions, `psutil` for system stats
- **Web & Parsing**: `requests` and `beautifulsoup4` for web searches
- **Environment**: `python-dotenv` for configuration
- **Database**: SQLite (built-in Python)
- **Packaging**: `packaging` for version handling

## 📦 Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/yourusername/tejas-assistant.git
   cd tejas-assistant
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set Up Environment**:
   - Create a `.env` file in the root directory.
   - Add your Gemini API key:
     ```
     GEMINI_API_KEY=your_api_key_here
     ```
   - Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey).

4. **System Requirements**:
   - Windows (primary), macOS/Linux (with adjustments).
   - Microphone for voice input.
   - Internet for Gemini API and web searches.

## 🚀 How to Run

1. Ensure your `.env` file is configured with the API key.
2. Run the main script:
   ```bash
   python main.py
   ```
3. Tejas will greet you and start listening for commands.

## 💬 Example Commands

- **Voice Commands**:
  - "Open Chrome" → Opens Google Chrome.
  - "Close Notepad" → Closes Notepad.
  - "Search for Python tutorials" → Performs a web search and speaks the result.
  - "Remember my meeting at 3 PM" → Saves a note in memory.
  - "Recall my meeting" → Retrieves and speaks the saved note.
  - "System status" → Reports CPU, RAM, battery, and internet status.
  - "Coding mode" → Opens VS Code, Command Prompt, and Chrome.

- **Text-Based Interaction** (for testing):
  - Modify `main.py` to use text input instead of voice for debugging.

## 🔮 Future Improvements

- **Enhanced Skills**: Add more modules like email integration, calendar management, or smart home control.
- **Multi-Platform Support**: Full compatibility with macOS and Linux.
- **Advanced AI**: Integrate with other LLMs or add custom fine-tuning.
- **GUI Interface**: Optional desktop app with a visual interface.
- **Security**: Encrypt stored memories and API keys.
- **Offline Mode**: Reduce dependency on internet for core functions.

## 🙏 Credits

Created by **Yesh Matekar**. Inspired by the original Jarvis concept. Built with ❤️ using open-source tools.

---

*Star this repo if you find Tejas helpful! Feel free to contribute or report issues.*
