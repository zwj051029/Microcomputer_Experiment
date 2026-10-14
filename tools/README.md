# 实验工具

已收到老师提供的 `MASM0.rar`，包含 MASM.EXE、LINK.EXE、TDEBUG.EXE、TC.EXE 和 KJ.ASM。基础汇编、链接和执行验证已通过。

- [配置与验证记录](../docs/environment.md)：工具版本、路径、运行方法和实际结果。
- [启动 DOSBox](start-dosbox.cmd)：调用本机已有 DOSBox，并加载项目独立配置。
- [DOSBox 配置](dosbox-lab.conf)：启动后挂载 `runtime/MASM/` 为 DOS 的 C 盘。
- [直接启动 TDEBUG 验证程序](start-tdebug.cmd)：加载 ENVTEST.EXE，可按 F7 单步。
- [TDEBUG 实际验证记录](../docs/tdebug-validation.md)：寄存器变化、截图与复现步骤。
- [基础程序放大调试入口](start-exp23-base.cmd)：加载RANK23.EXE，供自行查看名次数组和截图。
- [思考题2放大显示入口](start-exp23-show.cmd)：运行SHOW23.EXE，供自行截取十个成绩与名次。
- [实验2.3截图显示配置](dosbox-exp23-screenshots.conf)：采用normal2x forced放大文本显示。

原包解压副本位于本地 `tools/bin/course-masm/MASM0/`，运行副本位于 `runtime/MASM/`，工具程序不纳入 Git。

项目启动入口使用本地 `tools/bin/DOSBox-0.74-3/DOSBox.exe`。TDEBUG 加载程序、F7 单步、寄存器查看和正常退出已实际验证。TC 编辑器尚未启动验证。
