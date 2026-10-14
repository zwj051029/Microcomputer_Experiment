# 基础程序验证记录

验证日期：2026-10-14。

验证对象：`../src/RANK23.ASM`，包含第 25 页的 5 个填空及 RANK 初始化为 0 的修正。

实际使用课程提供的 MASM 5.00、LINK 3.60，在 DOSBox 0.74-3 中进行以下检查：

- 汇编：0 个警告、0 个严重错误；原始输出见 [assemble.txt](assemble.txt)。
- 链接：正常生成 RANK23.EXE；原始输出见 [link.txt](link.txt)。
- 执行：程序返回退出码 0；DOSBox 批处理检查结果见 [run.txt](run.txt)。

基础程序没有屏幕输出。以上执行检查不证明 RANK 内存内容已通过实际查看；名次数组的交互查看、截图及显示思考题尚未完成。名次预期值见 [实验说明](../guide.md)。

运行配置与 EXE、OBJ 等产物保存在本地 runtime，不提交 Git。
