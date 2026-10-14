# 实验2.3真实验证记录

验证日期：2026-10-14。

验证对象：`../src/RANK23.ASM`（基础名次程序，含5个填空及RANK初始化修正）与 `../src/SHOW23.ASM`（思考题2显示程序）。

实际使用课程提供的 MASM 5.00、LINK 3.60，在 DOSBox 0.74-3 中进行以下检查：

- 基础程序汇编：0警告、0严重错误，见 [assemble.txt](assemble.txt)。
- 基础程序链接：正常生成RANK23.EXE，见 [link.txt](link.txt)。
- 基础程序交互验证：TDEBUG实际运行到CS:0031，查看DS:0000成绩与DS:0020名次，并继续确认退出码0；见 [base-memory-observation.json](base-memory-observation.json) 和截图05、06。
- 显示程序汇编：0警告、0严重错误，见 [show-assemble.txt](show-assemble.txt)。
- 显示程序链接：正常生成SHOW23.EXE，见 [show-link.txt](show-link.txt)。
- 显示程序标准输出：[show-output.txt](show-output.txt)，从DOS真实输出文件直接复制。
- 显示程序退出检查：[show-exit.txt](show-exit.txt)、[show-gui-exit.txt](show-gui-exit.txt)，重定向运行和桌面运行均返回0。
- 独立检查：[verification.json](verification.json)、[check-summary.txt](check-summary.txt)，根据讲义成绩独立计算“比自己高的人数加1”，与两份程序实际结果逐项核对。
- 基础程序实际汇编地址：[base-assembled-addresses.txt](base-assembled-addresses.txt)。

基础程序的内存观察记录是对本次真实TDEBUG截图逐项手工转录，已经在JSON中明确标注来源；不是自动导出的内存文件。源码SHA256存于verification.json，便于确认验证对象。

7张截图的说明见 [截图索引](../../../reports/screenshots/exp23/README.md)。实际名次（十进制）：`4 7 2 9 1 6 5 8 3 10`。实际显示成绩与名次对应完整、顺序正确，第10名显示为10。

run.txt为此前基础程序正常退出检查记录；本次TDEBUG正常退出由06号截图另行留证。

运行配置与EXE、OBJ、LST等产物保存在本地runtime，不提交Git；源码、实际记录、核对脚本与原始截图保存于正式项目目录。
