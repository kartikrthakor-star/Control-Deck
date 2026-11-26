Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")

projectFolder = FSO.GetParentFolderName(WScript.ScriptFullName)

WshShell.CurrentDirectory = projectFolder

WshShell.Run """" & projectFolder & "\start_deck.bat" & """", 0, False

Set WshShell = Nothing
Set FSO = Nothing