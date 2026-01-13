# CODi - Code Optimization Diagnostics Intelligence

An AI-powered VS Code extension that automatically refactors and optimizes your code using Google's Gemini AI.

## Overview

CODi is a VS Code extension that leverages Google's Gemini 2.5 Flash model to intelligently refactor your code, add meaningful comments, and ensure consistent code style across Python, CSS, and JavaScript files.

## Features

- **AI-Powered Code Optimization**: Uses Google Gemini AI to analyze and refactor your code
- **Intelligent Commenting**: Automatically adds concise, meaningful comments to important code sections
- **Code Refactoring**: Ensures consistent variable naming (camelCase) and code structure
- **Multi-Language Support**: Works with Python, CSS, and JavaScript files
- **Language Server Protocol**: Built using the Language Server Protocol for robust IDE integration

## Installation

### Prerequisites

- Visual Studio Code v1.60.0 or higher
- Python 3.x installed on your system
- Node.js and npm

### Setup Steps

1. Clone the repository
```bash
git clone <repository-url>
cd CODi
```

2. Install Node.js dependencies
```bash
npm install
```

3. Install Python dependencies
```bash
pip install -r requirements.txt
```

4. Configure API Key

Create a `.env` file in the project root and add your Google API key:
```
API_KEY=your_google_api_key_here
```

5. Update the Python path

In `src/extension.js`, update the path to `main.py` to match your system:
```javascript
args: ['/path/to/your/CODi/src/main.py']
```

## Usage

1. Open a Python, CSS, or JavaScript file in VS Code
2. Right-click in the editor or use the command palette
3. Select "Optimize with CODi" from the code actions menu
4. The extension will analyze your code and apply optimizations automatically

## How It Works

CODi operates as a Language Server Protocol (LSP) implementation:

1. **Extension Activation**: When you open a supported file, the VS Code extension (`extension.js`) starts the Python language server
2. **Language Server**: The Python server (`main.py`) runs continuously, listening for optimization requests
3. **Code Analysis**: When triggered, the code is sent to Google's Gemini 2.5 Flash model
4. **AI Processing**: The AI refactors the code according to these rules:
   - Adds 3+ concise comments per function (max 7 words each)
   - Converts variables to camelCase
   - Refactors code while maintaining functionality
   - Removes unnecessary code
5. **Application**: The optimized code replaces the original content in your editor

## Configuration

The AI model is configured with the following parameters:
- **Model**: gemini-2.5-flash
- **Temperature**: 0.5 (balanced creativity and consistency)
- **Max Output Tokens**: 18,000

## Project Structure
```
CODi/
├── src/
│   ├── extension.js       # VS Code extension entry point
│   └── main.py           # Language server implementation
├── package.json          # Extension manifest
├── requirements.txt      # Python dependencies
└── .env                  # API key configuration (create this)
```

## Dependencies

### Node.js
- `vscode-languageclient`: ^8.0.0

### Python
Key dependencies include:
- `google-genai`: Google Generative AI SDK
- `pygls`: Python Language Server implementation
- `python-dotenv`: Environment variable management
- `lsprotocol`: Language Server Protocol types

See `requirements.txt` for the complete list.

## Supported Languages

- Python (`.py`)
- CSS (`.css`)
- JavaScript (`.js`)

## Development

To work on this extension:

1. Open the project in VS Code
2. Press F5 to launch a new VS Code window with the extension loaded
3. Open a supported file and test the optimization feature
4. Check the "Code Optimization Diagnostics intelligence" output channel for logs

## Troubleshooting

**Extension not activating:**
- Check the output channel "Code Optimization Diagnostics intelligence" for error messages
- Ensure Python 3 is installed and accessible via `python3` command
- Verify the path to `main.py` is correct in `extension.js`

**API errors:**
- Verify your Google API key is correctly set in the `.env` file
- Ensure you have sufficient API quota

**Code not being optimized:**
- Check that your file is one of the supported languages
- Look for error messages in the output channel

## License

[Add your license information here]

## Contributing

[Add contribution guidelines here]

## Author

Cameron Thornton

## Version

0.1.0 - Initial Release