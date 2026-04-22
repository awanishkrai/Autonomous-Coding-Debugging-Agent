from fastapi import FastAPI
app = FastAPI()
from LLM.Gemini import Gemini
class FileSystemTools:
    def __init__(self):
        self.logs=[]

    def ReadFile(self,fileName:str):
        with open(fileName,'r') as f:
            content = f.read()
        self.Log(f"File read: {fileName}")
        return content
    def WriteFile(self,fileName:str,content:str):
        with open(fileName,'w') as f:
            f.write(content)
        self.Log(f"File written: {fileName}")
    def appendFile(self,fileName:str,content:str):
        with open(fileName,'a') as f:
            f.write(content)
        self.Log(f"File appended: {fileName}")

class CodingTool:
    def __init__(self):
        self.logs=[]

    def CodeEditor(line:int,charStart:int,charEnd:int,newContent:str,fileName:str):
        with open(fileName,'r') as f:
            content = f.readlines()
        targetline = content[line-1]
        newline = targetline[:charStart] + newContent + targetline[charEnd: ]
        content[line-1] = newline
        with open(fileName,'w') as f:
            f.writelines(content)
        
    def CodeAnalyzer(fileName:str,Prompt:str):
        with open(fileName,'r')as f:
            content = f.read()
        result = Gemini.analyze_code(content,Prompt)
        return result
    def CodeGenerator(Prompt:str):
        result = Gemini.generate_code(Prompt)
        return result
    def CodeDebugger(fileName:str,Prompt:str):
        with open(fileName,'r')as f:
            content=f.readlines()
            result=Gemini.debug_code(content,Prompt)
            return result
    def Log(self,action:str):
        self.logs.append(action)
class AIengine:
    def __init__(self):
        self.coding_tool=CodingTool()