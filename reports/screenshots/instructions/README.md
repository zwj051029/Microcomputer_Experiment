# 指令系统真实运行截图

2026-10-14：课程 MASM 5.00、LINK 3.60、DOSBox 0.74-3。

先实际执行 ALL01.EXE、DIVERR.EXE，生成原始二进制记录，再由 DOS 程序 VIEW01.EXE 直接读取并分页显示。以下 JPEG 均为此时实际 DOSBox 窗口的原始截图，没有拼接、重绘或修改数值。

| 截图 | 内容 |
| --- | --- |
| [01-arithmetic-adjustment.jpg](01-arithmetic-adjustment.jpg) | ADD/ADC/SUB/SBB 两种初始CF、乘法、修正除法、DAA/AAA/DAS/AAD/AAM |
| [02-shifts-loop-comparison.jpg](02-shifts-loop-comparison.jpg) | 单次移位、10项移位/循环移位、LOOP、前5组CMP |
| [03-addressing-operators.jpg](03-addressing-operators.jpg) | 第6组CMP、10条寻址指令、8条TYPE/LENGTH/SIZE指令、首项跳转 |
| [04-conditional-jumps-a.jpg](04-conditional-jumps-a.jpg) | 条件跳转记录第一组 |
| [05-conditional-jumps-b.jpg](05-conditional-jumps-b.jpg) | 条件跳转记录第二组 |
| [06-conditional-jumps-c.jpg](06-conditional-jumps-c.jpg) | 条件跳转记录第三组 |
| [07-memory-divide-error.jpg](07-memory-divide-error.jpg) | A1/A2/A3实际字节及原DIV BL触发0号中断的记录 |

界面全部寄存器数值采用十六进制。FL为FLAGS原始字；OSZAPC依次表示OF、SF、ZF、AF、PF、CF。JUMP记录的DX=0001表示实际发生跳转，0000表示未跳转。

ADDRESS_3/5/7题目只问AL，截图显示完整AX时应取低两位。数据区未初始化字节以及AAM未定义标志位只代表本次观察，不得推广为确定初值或固定规则。

这些是DOS结果查看器截图，未将其标为TDEBUG单步截图。完整原始记录和逐页答案见 [软件实验目录](../../../software/exp01/guide.md)。
