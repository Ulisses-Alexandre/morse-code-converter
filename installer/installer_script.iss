; Inno Setup installer script for Morse Code Converter
; This file is used after creating the executable with PyInstaller.
;
; Steps:
; 1. Build the executable:
;    pyinstaller --onefile --windowed --icon=assets/morse_logo.ico --name MorseCodeConverter gui.py
;
; 2. Install Inno Setup on Windows.
;
; 3. Open this .iss file in Inno Setup Compiler.
;
; 4. Compile the installer.

[Setup]
AppName=Morse Code Converter
AppVersion=1.0
DefaultDirName={autopf}\Morse Code Converter
DefaultGroupName=Morse Code Converter
OutputDir=installer_output
OutputBaseFilename=MorseCodeConverterSetup
Compression=lzma
SolidCompression=yes
SetupIconFile=..\assets\morse_logo.ico

[Files]
Source: "..\dist\MorseCodeConverter.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Morse Code Converter"; Filename: "{app}\MorseCodeConverter.exe"
Name: "{commondesktop}\Morse Code Converter"; Filename: "{app}\MorseCodeConverter.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"