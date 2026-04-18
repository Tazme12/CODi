import os
from datetime import datetime
from google import genai
from dotenv import load_dotenv
from pygls.server import LanguageServer
import json
import re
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
    MessageType
)

load_dotenv()
API_KEY = os.getenv("API_KEY")

server = LanguageServer("ai-code-optimiser", "v0.1")

client = genai.Client(api_key=API_KEY)

def readPyTraining():
    with open("/Users/cameronthornton/CODi/training/reference.py", "r") as file:
        return file.read()

def readJSTraining():
    with open("/Users/cameronthornton/CODi/training/reference.js", "r") as file:
        return file.read()

pyTrain = readPyTraining()
jsTrain = readJSTraining()

generationConfig = {
    "temperature": 0.1,
    "maxOutputTokens": 18000,
}

@server.feature(TEXT_DOCUMENT_CODE_ACTION)
def codeActions(params: CodeActionParams):
    optimise = CodeAction(
        title="Optimise with C🫧Di",
        kind=CodeActionKind.RefactorRewrite,
        command=Command(
            title="Optimise with CODi",
            command="aiOptimiser.optimise",
            arguments=[params.text_document.uri, params.range]
        )
    )

    complete = CodeAction(
        title="Complete with C🫧Di",
        kind=CodeActionKind.RefactorRewrite,
        command=Command(
            title="Complete with CODi",
            command="aiComplete.complete",
            arguments=[params.text_document.uri, params.range]
        )
    )

    explain = CodeAction(
        title="Explain with C🫧Di",
        kind=CodeActionKind.RefactorRewrite,
        command=Command(
            title="Explain with CODi",
            command="aiExplain.explain",
            arguments=[params.text_document.uri, params.range]
        )
    )

    comment = CodeAction(
        title="Comment with C🫧Di",
        kind=CodeActionKind.RefactorRewrite,
        command=Command(
            title="Comment with CODi",
            command="aiComment.comment",
            arguments=[params.text_document.uri, params.range]
        )
    )
    
    return [optimise, complete, explain, comment]

@server.command("aiOptimiser.optimise")
def optimiseCommand(params):
    uri = params[0]
    rangeDict = params[1]
    document = server.workspace.get_text_document(uri)

    isSelected = (
        rangeDict['start']['line'] != rangeDict['end']['line'] or
        rangeDict['start']['character'] != rangeDict['end']['character']
    )

    if isSelected:
        startLine = rangeDict['start']['line']
        endLine = rangeDict['end']['line']
        lines = document.lines[startLine:endLine + 1]
        content = '\n'.join(lines)
        selectRange = Range(
            start=Position(line=startLine, character=rangeDict['start']['character']),
            end=Position(line=endLine, character=rangeDict['end']['character']))
    else:
        content = document.source
        docLength = len(document.lines)
        selectRange = Range(
            start=Position(line=0, character=0),
            end=Position(line=docLength, character=0))
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""Your job is to refactor the provided code. You must use 
        camel case for all function and variable names. You must eliminate global 
        mutable state by passing data structures as parameters instead. You must 
        replace any while loops used for iteration with for loops. You must replace 
        string concatenation and str() calls with f-strings. You must extract magic 
        numbers and hardcoded values to named constants at the top of the file. You 
        must flatten any nested if/else chains into if/elif chains. You must not add 
        new functionality or generate code beyond what is needed to refactor. You must 
        not add comments. You must not wrap output in markdown, and do not mention 
        it. The refactored code must behave identically to the original. You must not 
        display your thinking. Refactor the following code: {content}""",
    )
    
    edit = WorkspaceEdit(
        changes={
            uri: [
                TextEdit(
                    range=selectRange,
                    new_text=response.text
                )
            ]
        }
    )
    
    server.apply_edit(edit)


@server.command("aiComplete.complete")
def completeCommand(params):
    uri = params[0]
    rangeDict = params[1]
    document = server.workspace.get_text_document(uri)

    isSelected = (
        rangeDict['start']['line'] != rangeDict['end']['line'] or
        rangeDict['start']['character'] != rangeDict['end']['character']
    )

    if isSelected:
        startLine = rangeDict['start']['line']
        endLine = rangeDict['end']['line']
        lines = document.lines[startLine:endLine + 1]
        content = '\n'.join(lines)
        selectRange = Range(
            start=Position(line=endLine, character=rangeDict['end']['character']),
            end=Position(line=endLine, character=rangeDict['end']['character'])
        )
    else:
        server.show_message("Full document changes unavailable with this option.", MessageType.Error)
        return

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""You are given an INCOMPLETE function. Return ONLY the missing code that 
        completes it. You MUST NOT touch the code that is already there, you must understand 
        the nature in which the selected function is written and complete the function in 
        that way, you must not add any comments. You must complete the file in the most 
        simple, easy to understand and simplified version of the code you wish to add. 
        keep any subtle details from the original code such as the spacing indentation 
        and variable naming types. Do not add blank lines within functions. Maintain the 
        original spacing and line breaks exactly as they appear. Only add necessary line 
        breaks between functions or logical sections. Your job must ADD to the code, DO NOT 
        REPLACE IT. remove any markdown, and dont mention it. Read this file {content}. The 
        completed function must look like however in the right context when context is needed, 
        use this file {jsTrain}.""",
    )
    
    cleanedText = re.sub(r'\n\n\n+', '\n\n', response.text)
    
    historyEntry = {
        "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
        "command": "complete",
        "file": uri,
        "input": content,
        "output": cleanedText
    }
    
    historyPath = "/Users/cameronthornton/CODi/history/history.json"
    
    try:
        with open(historyPath, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []
    
    history.append(historyEntry)

    with open(historyPath, "w") as file:
        json.dump(history, file, indent=2)

    edit = WorkspaceEdit(
        changes={
            uri: [
                TextEdit(
                    range=selectRange,
                    new_text=cleanedText
                )
            ]
        }
    )

    strResponse = str(response)

    server.apply_edit(edit)

@server.command("aiExplain.explain")
def explainCommand(params):
    uri = params[0]
    rangeDict = params[1]
    document = server.workspace.get_text_document(uri)

    isSelected = (
        rangeDict['start']['line'] != rangeDict['end']['line'] or
        rangeDict['start']['character'] != rangeDict['end']['character']
    )

    if isSelected:
        startLine = rangeDict['start']['line']
        endLine = rangeDict['end']['line']
        lines = document.lines[startLine:endLine + 1]
        content = '\n'.join(lines)
        selectRange = Range(
            start=Position(line=startLine, character=rangeDict['start']['character']),
            end=Position(line=endLine, character=rangeDict['end']['character']))
    else:
        content = document.source
        docLength = len(document.lines)
        selectRange = Range(
            start=Position(line=0, character=0),
            end=Position(line=docLength, character=0))
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""Your purpose is to understand the content given to you 
        and give a simple, easy to understand explanation of the content you 
        have been given. Your explanation should be no more than 15 words long. 
        All explanations should be done in a comment underneath the content 
        you have been given. You can find the content in this file {content}""",
    )
    
    edit = WorkspaceEdit(
        changes={
            uri: [
                TextEdit(
                    range=selectRange,
                    new_text=response.text
                )
            ]
        }
    )
    
    server.apply_edit(edit)

@server.command("aiComment.comment")
def commentCommand(params):
    uri = params[0]
    rangeDict = params[1]
    document = server.workspace.get_text_document(uri)

    isSelected = (
        rangeDict['start']['line'] != rangeDict['end']['line'] or
        rangeDict['start']['character'] != rangeDict['end']['character']
    )

    if isSelected:
        startLine = rangeDict['start']['line']
        endLine = rangeDict['end']['line']
        lines = document.lines[startLine:endLine + 1]
        content = '\n'.join(lines)
        selectRange = Range(
            start=Position(line=startLine, character=rangeDict['start']['character']),
            end=Position(line=endLine, character=rangeDict['end']['character']))
    else:
        content = document.source
        docLength = len(document.lines)
        selectRange = Range(
            start=Position(line=0, character=0),
            end=Position(line=docLength, character=0))
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""Your purpose is only to add comments to 
        the given code. You must not add, change, fix or 
        delete any code. Remove any markdown, and do not 
        mention it. (comments should only be about the 
        individual important lines of code, comments should 
        be no more than 7 words, there should be a minimum 
        of 3 comments per function or key section of code. 
        comments should be put above the intended line and 
        not next to it, there must not be a comment for every 
        line of code). Read this file {content}""",
    )
    
    edit = WorkspaceEdit(
        changes={
            uri: [
                TextEdit(
                    range=selectRange,
                    new_text=response.text
                )
            ]
        }
    )
    
    server.apply_edit(edit)

if __name__ == "__main__":
    server.start_io()