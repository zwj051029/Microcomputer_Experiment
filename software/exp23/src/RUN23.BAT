@echo off
masm RANK23,RANK23,RANK23; > R23ASM.LOG
if errorlevel 1 goto failed
link RANK23; > R23LINK.LOG
if errorlevel 1 goto failed
RANK23
if errorlevel 1 goto failed
echo EXIT_CODE_0 > R23RUN.LOG
masm SHOW23; > SHWASM.LOG
if errorlevel 1 goto failed
link SHOW23; > SHWLINK.LOG
if errorlevel 1 goto failed
SHOW23 > SHWOUT.TXT
if errorlevel 1 goto failed
echo EXIT_CODE_0 > SHWRUN.LOG
goto done
:failed
echo RUN_FAILED > SHWRUN.LOG
:done
