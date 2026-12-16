
Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")

ProjectPath = FSO.GetParentFolderName(WScript.ScriptFullName)

WshShell.CurrentDirectory = ProjectPath

PythonPath = ProjectPath & "\.venv\Scripts\python.exe"

Command = """" & PythonPath & """ -m uvicorn main:app --host 0.0.0.0 --port 8000"

WshShell.Run Command, 0, False

Set WshShell = Nothing
Set FSO = Nothing