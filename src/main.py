import os
from google import genai
from dotenv import load_dotenv
from pygls.server import LanguageServer
from lsprotocol.types import (
    TEXT_DOCUMENT_CODE_ACTION,
    CodeAction,
    CodeActionKind,
    CodeActionParams,
    Command,
    TextEdit,
    WorkspaceEdit,
    Range,
    Position,
)

load_dotenv()
API_KEY = os.getenv("API_KEY")

server = LanguageServer("ai-code-optimiser", "v0.1")

client = genai.Client(api_key=API_KEY)

generationConfig = {
    "temperature": 0.5,
    "maxOutputTokens": 18000,
}

@server.feature(TEXT_DOCUMENT_CODE_ACTION)
def codeActions(params: CodeActionParams):
    action = CodeAction(
        title="Optimise with C🫧Di",
        kind=CodeActionKind.RefactorRewrite,
        command=Command(
            title="Optimise with AI",
            command="aiOptimiser.optimise",
            arguments=[params.text_document.uri, params.range]
        )
    )
    
    return [action]

@server.command("aiOptimiser.optimise")
def optimiseCommand(params):
    uri = params[0]
    rangeDict = params[1]
    rangeParam = Range(
        start=Position(line=rangeDict['start']['line'], character=rangeDict['start']['character']),
        end=Position(line=rangeDict['end']['line'], character=rangeDict['end']['character'])
    )
    document = server.workspace.get_text_document(uri)
    # content = document.source

    if rangeParam.start.line != rangeParam.end.line or rangeParam.start.character != rangeParam.end.character:
        lines = document.lines[rangeParam.start.line:rangeParam.end.line + 1]
        content = '\n'.join(lines)
    else:
        content = document.source
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""Your job is to fix, add comments and 
        refactor code (comments should only be about the 
        individual important lines of code, comments should 
        be no more than 7 words, there should be a minimum 
        of 3 comments per function or key section of code. 
        comments should be put above the intended line and 
        not next to it, there must not be a comment for 
        every line of code), you must not change 
        anything that does not need to be changed all 
        variables must be in camel case and the code 
        must still work the same way or the intended way. 
        you must not display your thinking. remove any markdown,
        and dont mention it. You also must not generate any code 
        that is not necessary to be generated, your purpose is 
        to fix, add comments and refactor code, not to create 
        entire files of code. Read this file {content}""",
    )
    
    # lineCount = len(document.lines)
    # fullRange = Range(
    #     start=Position(line=0, character=0),
    #     end=Position(line=lineCount, character=0)
    # )
    
    edit = WorkspaceEdit(
        changes={
            uri: [
                TextEdit(
                    range=rangeParam,
                    new_text=response.text
                )
            ]
        }
    )
    
    server.apply_edit(edit)


if __name__ == "__main__":
    server.start_io()

# subprocess.run(['open', '-a', 'Visual Studio Code', filename])
# subprocess.run(['open', '-a', 'Visual Studio Code', 'changed-code.py'])

# def showDiffWithAccept(oldFile, newFile):
#     with open(oldFile, 'r') as file:
#         oldLines = file.readlines()
    
#     with open(newFile, 'r') as file:
#         newLines = file.readlines()
    
#     diff = difflib.unified_diff(oldLines, newLines, fromfile='Original', tofile='Refactored', lineterm='')
    
#     choice = input("Accept changes? (y/n): ").lower()
    
#     if choice == 'y':
#         with open(oldFile, 'w') as file:
#             file.writelines(newLines)
#         print(f"Changes applied to {oldFile}")
#     elif choice == 'n':
#         print("Changes rejected")

# showDiffWithAccept(filename, 'changed-code.py')