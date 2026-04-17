# CODi - Code Optimisation Diagnostics Intelligence

An AI-powered VS Code extension that automatically refactors, optimises, and completes your code using Google's Gemini AI.

## Overview

CODi is a VS Code extension that leverages Google's Gemini 2.5 Flash model to intelligently refactor your code, add meaningful comments, ensure consistent code style, and complete partially written functions across Python, CSS, HTML, and JavaScript files.

## Features

- **AI-Powered Code Optimisation**: Uses Google Gemini AI to analyse and refactor your code
- **Intelligent Code Completion**: Automatically completes partially written functions while maintaining your coding style
- **Smart Commenting**: Automatically adds concise, meaningful comments to important code sections
- **Selective Optimisation**: Works on selected text or entire files
- **Code Refactoring**: Ensures consistent variable naming (camelCase) and code structure
- **Multi-Language Support**: Works with Python, CSS, HTML, and JavaScript files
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

[Click here to create API key](https://aistudio.google.com/projects)
```
API_KEY=your_google_api_key_here
```

5. Update the Python path

In `src/extension.js`, update the path to `main.py` to match your system:
```javascript
args: ['/path/to/your/CODi/src/main.py']
```

## Usage

CODi provides two main features accessible through the code actions menu:

### 1. Optimise with CODi

Refactors and adds comments to your code.

**Full File Optimisation:**
1. Open a Python, CSS, or JavaScript file in VS Code
2. Right-click anywhere in the editor (without selecting text)
3. Select "Optimise with C🫧Di" from the code actions menu
4. The entire file will be analysed and optimised

**Selected Text Optimisation:**
1. Select the code you want to optimise
2. Right-click on the selection
3. Select "Optimise with C🫧DI" from the code actions menu
4. Only the selected code will be refactored

### 2. Complete with CODI

Completes partially written functions while maintaining your coding style.

**Usage:**
1. Select the incomplete function or code block you want to complete
2. Right-click on the selection
3. Select "Complete with C🫧Di" from the code actions menu
4. The AI will complete your function while preserving your coding style

**Note:** The "Complete" feature requires text selection and will not work on full documents.

## How It Works

CODi operates as a Language Server Protocol (LSP) implementation:

1. **Extension Activation**: When you open a supported file, the VS Code extension (`extension.js`) starts the Python language server
2. **Language Server**: The Python server (`main.py`) runs continuously, listening for optimisation and completion requests
3. **Code Analysis**: When triggered, the code (selected or full file) is sent to Google's Gemini 2.5 Flash model
4. **AI Processing**: 
   - **Optimise**: Refactors code with these rules:
     - Adds 3+ concise comments per function (max 7 words each)
     - Converts variables to camelCase
     - Refactors code while maintaining functionality
     - Removes unnecessary code
     - Does not add comments to every line
   - **Complete**: Completes functions with these rules:
     - Preserves existing code without changes
     - Matches the original coding style
     - Maintains spacing and indentation patterns
     - Completes code in a simple, easy-to-understand way
     - Does not add comments
     - Only adds code, never replaces existing code
5. **Application**: The optimised or completed code replaces the selected text in your editor

## Configuration

The AI model is configured with the following parameters:
- **Model**: gemini-2.5-flash
- **Temperature**: 0.1 (balanced creativity and consistency)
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
- HTML (`.html`)

## Development

To work on this extension:

1. Open the project in VS Code
2. Press F5 to launch a new VS Code window with the extension loaded\
2a.  Ensure Run & Debug is running "Run Extension"
3. Open a supported file and test the optimisation feature
4. Check the "Code optimisation Diagnostics intelligence" output channel for logs

## Troubleshooting

**Extension not activating:**
- Check the output channel "Code Optimisation Diagnostics intelligence" for error messages
- Ensure Python 3 is installed and accessible via `python3` command
- Verify the path to `main.py` is correct in `extension.js`

**API errors:**
- Verify your Google API key is correctly set in the `.env` file
- Ensure you have sufficient API quota

**Code not being optimised:**
- Check that your file is one of the supported languages
- Look for error messages in the output channel

**"Full document changes unavailable with this option" error:**
- This appears when trying to use "Complete with C🫧Di" without selecting text
- The Complete feature requires text selection to work
- Select the code you want to complete and try again

## Tips for Best Results

### Using Optimise
- Use on full files for comprehensive refactoring
- Use on selected text when you only want to improve specific sections
- Works best with complete functions or logical code blocks

### Using Complete
- Always select the incomplete function or code block before triggering
- Include enough context (function signature, variable declarations) for accurate completion
- The AI will match your existing coding style, spacing, and indentation
- Best used for completing partially written functions, not generating entire files

## Author

Cameron Thornton

## Version

0.1.0 - Initial Release
