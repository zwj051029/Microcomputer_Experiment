@echo off
setlocal
set "DOSBOX_EXE=%~dp0bin\DOSBox-0.74-3\DOSBox.exe"
if not exist "%DOSBOX_EXE%" (
    echo DOSBox executable not found.
    exit /b 1
)
if not exist "%~dp0..\runtime\MASM\ENVTEST.EXE" (
    echo ENVTEST.EXE not found. Assemble and link ENVTEST.ASM first.
    exit /b 1
)
cd /d "%~dp0..\runtime"
"%DOSBOX_EXE%" -conf "%~dp0dosbox-lab.conf" -c "TDEBUG ENVTEST.EXE" -noconsole
endlocal
