# 软件环境验证截图

这些截图用于证明工具环境的加载、单步、寄存器查看和退出验证，不作为课程实验题目的最终打印图片。最终打印采用exp23/student目录中的两张学生原始PNG。

本目录的图像均为捕获工具返回的原始JPEG数据，扩展名已校正为.jpg，没有更改画面或运行数值。

| 文件 | 内容 |
| --- | --- |
| tdebug-00-dosbox063-step-failed.jpg | DOSBox0.63中实际出现的单步异常，保留失败证据 |
| tdebug-01-loaded.jpg | 早期加载对照画面 |
| tdebug-01-loaded-0743.jpg | DOSBox0.74-3下ENVTEST成功加载 |
| tdebug-02-data-address.jpg | 第一步MOV AX,DATA后的数据段地址 |
| tdebug-03-ds-initialized.jpg | MOV DS,AX后的数据段初始化 |
| tdebug-04-ax-1234.jpg | MOV AX,1234H后的寄存器值 |
| tdebug-05-ax-2345.jpg | ADD AX,1111H后AX=2345H |
| tdebug-06-exit-code-0.jpg | 正常退出码0 |
| tdebug-07-reset.jpg | Ctrl+F2复位后的入口状态 |

具体环境、版本、失败与通过范围见 [TDEBUG验证记录](../../../docs/tdebug-validation.md)。
