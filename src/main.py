import tkinter as tk
import os
from google import genai
import subprocess
import difflib
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

filename = "test.py"

with open(filename, "r") as file:
    content = file.read()

client = genai.Client(api_key=api_key)

generation_config = {
    "temperature": 0.5,
    "maxOutputTokens": 18000,
}

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""Your job is to fix add comments and 
    refactor code (comments should only be about the 
    individual important lines of code, comments should 
    be no more than 7 words), you must not change 
    anything that does not need to be changed all 
    variables must be in camel case and the code 
    must still work the same way or the intended way. 
    you must not display your thinking. remove any markdown,
    and dont mention it. Read this file {content}""",
)


with open("changed-code.py", "w") as file:
    file.write(response.text)

with open("changed-code.py", "r") as file:
    updatedContent = file.read()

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
#         print(f"✅ Changes applied to {oldFile}")
#     elif choice == 'n':
#         print("❌ Changes rejected")

# showDiffWithAccept(filename, 'changed-code.py')