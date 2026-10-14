# 指令系统实验

## 当前状态

指令系统位于正文第9—16页。2026-10-14已依据讲义编写完整必做题批量验证程序，并使用课程MASM 5.00、LINK 3.60、DOSBox 0.74-3实际执行。记录107条寄存器/标志/跳转结果及一次原DIV BL除法异常；两份验证程序和结果查看器均汇编0警告、0错误，正常链接。

## 答案与证据

- [逐页填空答案](answers.md)：根据本次实际记录生成。
- [完整可读运行记录](results/actual-results.txt)、[结构化记录](results/actual-results.json)。
- 原始二进制：[all01.bin](results/all01.bin)、[divide-error.bin](results/divide-error.bin)。
- [7张真实DOSBox截图与说明](../../reports/screenshots/instructions/README.md)。
- `results/`中的all01、divide、viewer汇编与链接日志，以及actual-exit.txt保留实际工具输出。

## 完整源文件

- [ALL01.ASM](src/ALL01.ASM)：全部必做题的正常执行验证，包括修正后的16位除法。
- [DIVERR.ASM](src/DIVERR.ASM)：实际执行原8位DIV BL，捕获0号中断并恢复原中断向量。
- [VIEW01.ASM](src/VIEW01.ASM)：读取真实二进制记录，分页显示供查看与截图。
- [RUN01.BAT](src/RUN01.BAT)：编译和执行两个验证程序。
- CHK01.ASM及instruction-check.json为此前的部分核对记录，覆盖不完整；本次以ALL01和actual-results为准。

ASM与BAT为GBK/CRLF，以适配教师MASM；Markdown、JSON和Python为UTF-8。

## 再次运行

1. 将ALL01.ASM、DIVERR.ASM、VIEW01.ASM和RUN01.BAT复制到项目runtime/MASM目录。
2. 在已经配置的DOSBox中执行 `RUN01.BAT`，然后核对A01ASM.LOG、DEASM.LOG均为0严重错误，A01LINK.LOG、DELINK.LOG链接成功，A01RUN.LOG记录EXIT_CODE_0。
3. 执行 `MASM VIEW01;`、`LINK VIEW01;`，预期生成结果查看器。
4. 执行 `VIEW01`，预期显示本次实际记录；按任意键翻页，共7个画面。
5. 原始文件A01.BIN与DE.BIN保存在runtime/MASM。使用Python3执行 `python software/exp01/verify.py parse` 可解析并保存到正式results目录；随后执行 `python software/exp01/make_answers.py` 更新逐页答案。

如需重新生成源程序，可用Python3依次执行 `python software/exp01/verify.py build` 和 `python software/exp01/make_viewer.py`。正式完整ASM已保存，日常使用无需重新生成。

## 运行条件与边界

- ADC/SBB主表使用明确的初始CF=0，同时保存初始CF=1的真实对照结果；讲义未指定该初始值。
- AAM的CF/AF未定义，本次观察均为0。数据定义中的?未初始化，本次看到的00不能视为题目指定初值。
- MASM5中直接内存地址需显式DS覆盖；寻址题两个[0000H]读操作写为DS:[0000H]，其余仍按讲义寻址方式执行。
- 1.9（3）定义为避免与另一题重名，采用对应的T1/T2/T3/T4名称；实际执行8条MOV，记录AX。
- 讲义LOOP后的HLT仅作观察停止位置。本批量程序在循环结束立即保存结果，随后输出和正常退出，没有把HLT当成DOS退出指令。
- 截图是DOS结果查看器对实际记录的显示，未声称每题已在TDEBUG中逐条交互单步。
