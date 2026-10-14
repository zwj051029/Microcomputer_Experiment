# 软件环境配置与验证

## 当前结论

老师提供的 `MASM0.rar` 已完成基础汇编、链接和运行验证。TDEBUG 的程序加载、F7 单步、寄存器查看及正常退出也已实际通过，详见 [交互调试验证记录](tdebug-validation.md)。项目运行入口已切换到 DOSBox 0.74-3；TC 编辑器尚未启动验证。

## 已确认的工具

| 工具 | 已确认版本 | 来源 | 验证情况 |
| --- | --- | --- | --- |
| DOSBox | 0.74-3，实际窗口标题确认 | 官方发布文件，安装到项目工具目录 | TDEBUG 加载、单步、寄存器查看、退出均通过 |
| 旧版 DOSBox | 0.63，实际执行 `-version` 获取 | 本机 Multisim 随附 | 仅基础工具链已通过；本次交互单步异常，不作为当前入口 |
| MASM.EXE | Microsoft Macro Assembler 5.00 | 老师的压缩包 | 实际汇编：0 警告、0 严重错误 |
| LINK.EXE | Microsoft Overlay Linker 3.60 | 老师的压缩包 | 实际链接生成 ENVTEST.EXE |
| TDEBUG.EXE | Turbo Debugger 3.00 | 老师的压缩包 | 帮助、加载 EXE、F7 单步、查看寄存器、F9 正常退出均实际通过 |
| TC.EXE | Turbo C 2.0，读取文件内版本信息 | 老师的压缩包 | 尚未启动验证；简介允许使用其他文本编辑器 |

简介写的是 `TDEBUG.COM`，实际工具包提供 `TDEBUG.EXE`。操作时使用实际文件名，DOS 中输入 `TDEBUG` 即可调用该 EXE。

## 本机位置

| 用途 | 路径 |
| --- | --- |
| 教师原始压缩包 | `C:\Users\Administrator\Downloads\MASM0.rar` |
| 原包解压副本 | `E:\Microcomputer_Experiment\tools\bin\course-masm\MASM0` |
| DOS 编译运行目录 | `E:\Microcomputer_Experiment\runtime\MASM` |
| 当前 DOSBox | `E:\Microcomputer_Experiment\tools\bin\DOSBox-0.74-3\DOSBox.exe` |
| 保留的旧版 DOSBox | `D:\Software_App\Multisim\Circuit Design Suite 14.0\DOSBox\DOSBox.exe` |
| 项目独立配置 | `E:\Microcomputer_Experiment\tools\dosbox-lab.conf` |
| 启动入口 | `E:\Microcomputer_Experiment\tools\start-dosbox.cmd` |
| 直接启动验证程序调试 | `E:\Microcomputer_Experiment\tools\start-tdebug.cmd` |

没有修改 Multisim 随附文件或其配置。当前启动脚本通过相对路径定位项目内 DOSBox；项目移动后，需要修改配置文件的挂载路径。

原压缩包 SHA256：`4999D9FE0686AE32A5741D8EC865BF802CFB7B4B026078D69BFC917980B7D056`。

## 进入实验环境

1. 双击 [start-dosbox.cmd](../tools/start-dosbox.cmd)。预期打开 DOSBox，自动挂载项目运行目录并切换到 `C:\>`。
2. 输入 `DIR`，应能看到 MASM.EXE、LINK.EXE、TDEBUG.EXE、TC.EXE、KJ.ASM 和 ENVTEST.ASM。
3. 编辑正式源码时使用项目 `software/` 中的文件，再复制到 `runtime/MASM/` 编译。

若手动打开 DOSBox，可以执行以下命令进入同一目录：

```text
MOUNT C E:\Microcomputer_Experiment\runtime\MASM
C:
```

## 实际验证记录

验证源程序：[ENVTEST.ASM](../software/verification/ENVTEST.ASM)。程序计算 `1234H + 1111H`，核对结果是否为 `2345H`，成功时显示 `ENVIRONMENT OK` 并以返回码 0 退出。

在 DOSBox 内实际执行了：

```text
MASM ENVTEST;
LINK ENVTEST;
ENVTEST
```

| 环节 | 实际结果 | 输出记录 |
| --- | --- | --- |
| 汇编 | 0 Warning Errors，0 Severe Errors；生成 OBJ | [assemble.txt](../software/verification/results/assemble.txt) |
| 链接 | 生成 ENVTEST.EXE，无链接错误提示 | [link.txt](../software/verification/results/link.txt) |
| 执行 | 输出 ENVIRONMENT OK | [run.txt](../software/verification/results/run.txt) |
| 返回状态 | PASS，对应程序返回码 0 | [status.txt](../software/verification/results/status.txt) |
| 调试器命令行启动 | `TDEBUG -h` 输出帮助并正常返回 DOS | [debug-help.txt](../software/verification/results/debug-help.txt) |

上述基础工具链日志来自最初 DOSBox 0.63 的独立无窗口验证。后续交互验证在 DOSBox 0.74-3 中实际操作并截图，见 [TDEBUG 验证记录](tdebug-validation.md)，两类记录分别保留。

## 源文件与后续检查

- 文档使用 UTF-8。
- 验证源码采用 **GBK 编码、CRLF 换行**，含中文注释，已通过 MASM 5.00 实际汇编。后续课程源码可沿用该格式。
- `KJ.ASM` 为教师示例原件，已保留。本次验证使用独立 ENVTEST.ASM，没有修改教师示例，也没有将其当作已验证程序。
- TDEBUG 交互验证已完成，下一步可开展指令系统实验；源码行符号调试与 TC 编辑器不在本次通过范围内。
- 工具程序与编译产物保存在本地，不纳入 Git。
