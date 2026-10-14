@echo off
setlocal
rem 打开成绩名次显示程序的放大窗口，供自行截图
set "EXP23_DOSBOX=%~dp0bin\DOSBox-0.74-3\DOSBox.exe"
if not exist "%EXP23_DOSBOX%" (
    echo DOSBox executable not found.
    pause
    exit /b 1
)
if not exist "%~dp0..\runtime\MASM\SHOW23.EXE" (
    echo SHOW23.EXE not found. Please compile the source first.
    pause
    exit /b 1
)
cd /d "%~dp0..\runtime"
"%EXP23_DOSBOX%" -conf "%~dp0dosbox-exp23-screenshots.conf" -noconsole -c "cls" -c "SHOW23"
endlocal
