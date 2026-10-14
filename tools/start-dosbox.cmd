@echo off
setlocal
set "DOSBOX_EXE=%~dp0bin\DOSBox-0.74-3\DOSBox.exe"
if not exist "%DOSBOX_EXE%" (
    echo DOSBox executable not found.
    exit /b 1
)
cd /d "%~dp0..\runtime"
"%DOSBOX_EXE%" -conf "%~dp0dosbox-lab.conf" -noconsole
endlocal
