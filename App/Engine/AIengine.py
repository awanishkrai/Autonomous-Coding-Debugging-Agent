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
        self.coding_tool=CodingTool()from fastapi import FastAPI
from LLM.Gemini import Gemini
from Memory.memory_manager import MemoryManager
from Tools.utility_tools import SystemTools, ValidationTools, ProjectTools
from typing import List, Dict, Any

class FileSystemTools:
    def __init__(self):
        self.logs = []

    def ReadFile(self, fileName: str) -> str:
        """Read the contents of a file"""
        try:
            with open(fileName, 'r', encoding='utf-8') as f:
                content = f.read()
            self.Log(f"File read: {fileName}")
            return content
        except Exception as e:
            error_msg = f"Error reading file {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def WriteFile(self, fileName: str, content: str) -> None:
        """Write content to a file"""
        try:
            with open(fileName, 'w', encoding='utf-8') as f:
                f.write(content)
            self.Log(f"File written: {fileName}")
        except Exception as e:
            error_msg = f"Error writing file {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def AppendFile(self, fileName: str, content: str) -> None:
        """Append content to a file"""
        try:
            with open(fileName, 'a', encoding='utf-8') as f:
                f.write(content)
            self.Log(f"File appended: {fileName}")
        except Exception as e:
            error_msg = f"Error appending to file {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def Log(self, action: str) -> None:
        """Log an action"""
        self.logs.append(action)
        print(f"LOG: {action}")  # Also print to console for debugging

class CodingTool:
    def __init__(self):
        self.logs = []
        self.gemini = Gemini()

    def CodeEditor(self, line: int, charStart: int, charEnd: int, newContent: str, fileName: str) -> None:
        """Edit code at specific position in file"""
        try:
            with open(fileName, 'r', encoding='utf-8') as f:
                content = f.readlines()

            if line > len(content) or line < 1:
                raise ValueError(f"Line {line} is out of range")

            target_line = content[line - 1]
            new_line = target_line[:charStart] + newContent + target_line[charEnd:]
            content[line - 1] = new_line

            with open(fileName, 'w', encoding='utf-8') as f:
                f.writelines(content)

            self.Log(f"Code edited in {fileName} at line {line}")
        except Exception as e:
            error_msg = f"Error editing code in {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def CodeAnalyzer(self, fileName: str, prompt: str) -> str:
        """Analyze code in file"""
        try:
            with open(fileName, 'r', encoding='utf-8') as f:
                content = f.read()

            result = self.gemini.analyze_code(content, prompt)
            self.Log(f"Code analyzed: {fileName}")
            return result
        except Exception as e:
            error_msg = f"Error analyzing code in {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def CodeGenerator(self, prompt: str) -> str:
        """Generate code based on prompt"""
        try:
            result = self.gemini.generate_code(prompt)
            self.Log("Code generated")
            return result
        except Exception as e:
            error_msg = f"Error generating code: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def CodeDebugger(self, fileName: str, prompt: str) -> str:
        """Debug code in file"""
        try:
            with open(fileName, 'r', encoding='utf-8') as f:
                content = f.readlines()

            result = self.gemini.debug_code(content, prompt)
            self.Log(f"Code debugged: {fileName}")
            return result
        except Exception as e:
            error_msg = f"Error debugging code in {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def ExplainCode(self, fileName: str) -> str:
        """Explain what the code does"""
        try:
            with open(fileName, 'r', encoding='utf-8') as f:
                content = f.read()

            result = self.gemini.explain_code(content)
            self.Log(f"Code explained: {fileName}")
            return result
        except Exception as e:
            error_msg = f"Error explaining code in {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def SuggestImprovements(self, fileName: str) -> str:
        """Suggest improvements for the code"""
        try:
            with open(fileName, 'r', encoding='utf-8') as f:
                content = f.read()

            result = self.gemini.suggest_improvements(content)
            self.Log(f"Improvements suggested for: {fileName}")
            return result
        except Exception as e:
            error_msg = f"Error suggesting improvements for {fileName}: {str(e)}"
            self.Log(error_msg)
            raise Exception(error_msg)

    def Log(self, action: str) -> None:
        """Log an action"""
        self.logs.append(action)
        print(f"LOG: {action}")  # Also print to console for debugging

class AIengine:
    def __init__(self):
        self.file_tools = FileSystemTools()
        self.coding_tool = CodingTool()
        self.memory_manager = MemoryManager()
        self.system_tools = SystemTools()
        self.validation_tools = ValidationTools()
        self.project_tools = ProjectTools()
        self.logs = []

    def get_logs(self) -> List[str]:
        """Get all logs from the engine"""
        all_logs = (
            self.logs +
            self.file_tools.logs +
            self.coding_tool.logs +
            self.system_tools.logs +
            self.validation_tools.logs +
            self.project_tools.logs
        )
        return all_logs

    def log_action(self, action: str) -> None:
        """Log an action in the main engine"""
        self.logs.append(action)
        print(f"ENGINE LOG: {action}")

    def process_user_request(self, user_input: str) -> str:
        """Process a user request and generate a response"""
        # This is a simple implementation - in a real system this would be more sophisticated
        try:
            # Store the conversation in memory
            response = f"Processing request: {user_input}"
            self.memory_manager.add_conversation(user_input, response)
            self.log_action(f"User request processed: {user_input}")
            return response
        except Exception as e:
            error_msg = f"Error processing request: {str(e)}"
            self.log_action(error_msg)
            return error_msg

# Create FastAPI app instance
app = FastAPI(title="Autonomous Coding & Debugging Agent", version="1.0.0")

# Create AI engine instance
ai_engine = AIengine()