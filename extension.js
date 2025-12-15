const vscode = require('vscode');
const { LanguageClient, TransportKind } = require('vscode-languageclient/node');

let client;
let outputChannel;

function activate(context) {
  outputChannel = vscode.window.createOutputChannel('AI Code Optimizer Debug');
  outputChannel.appendLine('Extension activating...');
  
  const serverOptions = {
    command: 'python3',
    args: ['/Users/cameronthornton/CODi/src/main.py'],
    transport: TransportKind.stdio
  };
  
  const clientOptions = {
    documentSelector: [{ scheme: 'file', language: 'python' }],
    synchronize: {
      fileEvents: vscode.workspace.createFileSystemWatcher('**/*.py')
    },
    outputChannel: outputChannel
  };
  
  client = new LanguageClient(
    'aiCodeOptimizer',
    'AI Code Optimizer',
    serverOptions,
    clientOptions
  );
  
  outputChannel.appendLine('Starting language client...');
  
  client.start().then(() => {
    outputChannel.appendLine('Language client started successfully!');
  }).catch(err => {
    outputChannel.appendLine('ERROR: ' + err.toString());
    vscode.window.showErrorMessage('AI Code Optimizer failed: ' + err.message);
  });
}

function deactivate() {
  if (!client) {
    return undefined;
  }
  return client.stop();
}

module.exports = {
  activate,
  deactivate
};