@echo off
masm ALL01; > A01ASM.LOG
if errorlevel 1 goto failed
link ALL01; > A01LINK.LOG
if errorlevel 1 goto failed
ALL01 > A01.BIN
if errorlevel 1 goto failed
masm DIVERR; > DEASM.LOG
if errorlevel 1 goto failed
link DIVERR; > DELINK.LOG
if errorlevel 1 goto failed
DIVERR > DE.BIN
if errorlevel 1 goto failed
echo EXIT_CODE_0 > A01RUN.LOG
goto done
:failed
echo RUN_FAILED > A01RUN.LOG
:done
