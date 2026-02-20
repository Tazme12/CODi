const vscode = require('vscode');
const { LanguageClient, TransportKind } = require('vscode-languageclient/node');

let client;
let outputChannel;

function activate(context) {
  outputChannel = vscode.window.createOutputChannel('Code Optimisation Diagnostics intelligence');
  
  const serverOptions = {
    command: 'python3',
    args: ['/Users/cameronthornton/CODi/src/main.py'],
    transport: TransportKind.stdio
  };
  
  const clientOptions = {
    documentSelector: [
      { scheme: 'file', language: 'python' },
      { scheme: 'file', language: 'css' },
      { scheme: 'file', language: 'javascript' },
      { scheme: 'file', language: 'html' }
    ],
    synchronize: {
      fileEvents: vscode.workspace.createFileSystemWatcher('**/*.{py, css, js, html}')
    },
    outputChannel: outputChannel
  };
  
  client = new LanguageClient(
    'aiCodeOptimiser',
    'AI Code Optimiser',
    serverOptions,
    clientOptions
  );
  
  client.start().then(() => {
    outputChannel.appendLine('CODi started successfully');
  }).catch(error => {
    outputChannel.appendLine('ERROR: ' + error.toString());
    vscode.window.showErrorMessage('Code Optimisation Diagnostics intelligence failed: ' + error.message);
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