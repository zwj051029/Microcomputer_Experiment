# 基础工具链验证

已使用老师提供的 MASM 5.00、LINK 3.60，以及本机已有的 DOSBox 0.63 完成实际汇编、链接和运行。

- [ENVTEST.ASM](ENVTEST.ASM)：完整验证程序，采用 GBK 编码与 CRLF 换行，中文注释。
- `results/`：实际执行输出，包含汇编、链接、程序输出、返回状态与 TDEBUG 帮助。
- 成功结果：输出 `ENVIRONMENT OK`，程序返回码为 0。
- 失败分支：输出 `ENVIRONMENT FAILED`，返回码为 1。

运行方法和工具位置见 [环境配置记录](../../docs/environment.md)。源码运行副本及生成的 OBJ、EXE 位于 `runtime/MASM/`，不提交 Git。

基础工具链验证不代替实验题目的上机结果。后续已在 DOSBox 0.74-3 中完成 TDEBUG 的实际加载、单步、寄存器查看与正常退出，见 [交互验证记录](../../docs/tdebug-validation.md)。
