# TDEBUG 交互调试验证

## 结论

在项目内 DOSBox 0.74-3、教师提供的 Turbo Debugger 3.00 和 ENVTEST.EXE 组合下，以下检查全部实际通过：加载 EXE、F7 单步执行、查看寄存器，以及 F9 运行后正常退出。

这是实际窗口操作的结果，不是命令行帮助启动，也不是按源码推导后冒充运行记录。

## 验证环境与程序

| 项目 | 实际使用 |
| --- | --- |
| DOSBox | `tools/bin/DOSBox-0.74-3/DOSBox.exe` |
| 配置 | `tools/dosbox-lab.conf`，core=normal、cycles=3000、memsize=16 |
| TDEBUG | 教师包中的 TDEBUG.EXE，Turbo Debugger 3.00 |
| 程序 | `runtime/MASM/ENVTEST.EXE`，由教师 MASM 5.00 与 LINK 3.60 生成 |
| 源码 | [ENVTEST.ASM](../software/verification/ENVTEST.ASM) |
| EXE SHA256 | `A4811297616437E38A7F73C50A0009F1BBBFD4FCA07B5691B0CF1D5F2EC1E7BE` |

## 为何切换 DOSBox

Multisim 附带的 DOSBox 0.63 已通过基础汇编、链接和直接运行检查，但本次 TDEBUG 单步时出现异常：第一步后 AX 未取得数据段地址，IP 显示 0002H，反汇编内容也异常，见 [失败截图](../reports/screenshots/environment/tdebug-00-dosbox063-step-failed.jpg)。因此没有将旧版的交互调试标记为通过。

随后使用官方 DOSBox 0.74-3，对同一个 TDEBUG.EXE 和 ENVTEST.EXE 重新检查，单步结果符合源码。项目启动入口已切换到这个通过验证的组合。旧版异常的底层原因未作代码级定位，不将对照结果扩大为所有旧版安装都存在相同问题。

官方下载来源：[DOSBox 下载页](https://www.dosbox.com/download.php?main=1)，其 Windows 链接指向 [SourceForge 项目发布文件](https://sourceforge.net/projects/dosbox/files/dosbox/0.74-3/DOSBox0.74-3-win32-installer.exe/download)。下载后已核对项目页公布的 SHA256：`a9e270217d12867c2609d9423d1b2ed83fcf7cd08aeeee3ab09a4afdf9e9418e`。

安装位置为本项目 `tools/bin/DOSBox-0.74-3/`。老师的汇编、链接和调试器文件未改动；Multisim 随附 DOSBox 文件也未改动。

## 实际单步记录

加载时程序从 CS:0000 开始。本次运行 CS=48B8H；数据段地址为 48ADH。

| 状态或已执行指令 | AX | DS | IP | 证据 |
| --- | --- | --- | --- | --- |
| 加载后，尚未执行第一条指令 | 0000H | 489DH | 0000H | [加载](../reports/screenshots/environment/tdebug-01-loaded-0743.jpg) |
| F7：`MOV AX,DATA` | 48ADH | 489DH | 0003H | [第 1 步](../reports/screenshots/environment/tdebug-02-data-address.jpg) |
| F7：`MOV DS,AX` | 48ADH | 48ADH | 0005H | [第 2 步](../reports/screenshots/environment/tdebug-03-ds-initialized.jpg) |
| F7：`MOV AX,1234H` | 1234H | 48ADH | 0008H | [第 3 步](../reports/screenshots/environment/tdebug-04-ax-1234.jpg) |
| F7：`ADD AX,1111H` | 2345H | 48ADH | 000BH | [第 4 步](../reports/screenshots/environment/tdebug-05-ax-2345.jpg) |

右侧 CPU 寄存器区可读取 AX、BX、CX、DX、SI、DI、BP、SP、DS、ES、SS、CS、IP 及标志位。单步中 AX、DS、IP 的变化已直接观察并截图。

其中段地址是本次加载分配值，重新启动后可能不同；不要将 48ADH、48B8H 当作实验固定常数。对未修改的验证程序，应重点核对 AX=1234H、加法后 AX=2345H，以及相应指令偏移。

## 继续运行与复位

从加法后的状态按 F9，实际得到 `Terminated, exit code 0`，见 [正常退出截图](../reports/screenshots/environment/tdebug-06-exit-code-0.jpg)。

关闭状态提示后，按 Ctrl+F2 复位，实际 IP 回到 0000H，DS 回到程序启动时的段地址，见 [复位截图](../reports/screenshots/environment/tdebug-07-reset.jpg)。复位后的其他通用寄存器不必全部为零，不能仅据此判定失败。

## 用户复现步骤

1. 双击 [start-tdebug.cmd](../tools/start-tdebug.cmd)，直接进入 ENVTEST.EXE 的 TDEBUG 窗口；或双击 [start-dosbox.cmd](../tools/start-dosbox.cmd)，在 DOS 环境输入 `TDEBUG ENVTEST.EXE`。
2. 如出现 `Program has no symbol table`，按 Enter 关闭。该 EXE 未携带调试符号，所以本次验证使用反汇编机器指令，不声称具备源码行调试。
3. 确认 CPU 窗口左侧显示指令，右侧显示寄存器，IP 在 0000H。
4. 按 F7，一次执行一条指令；待右上角从 RUNNING 回到 READY 后再读取寄存器、继续下一步。
5. 按上表检查前四步。固定结果应为 AX 从数据段地址变到 1234H，再变到 2345H。
6. 按 F9 运行剩余程序，应弹出正常终止、退出码 0 的提示。
7. 按 Enter 关闭提示，再按 Ctrl+F2 复位。复位后可以重新单步。

截图来自此次真实交互验证，保存在 `reports/screenshots/environment/`，不作为课程实验题目的结果截图使用。
