# 实验2.3真实运行截图

2026-10-14：MASM 5.00、LINK 3.60、TDEBUG 3.00、DOSBox 0.74-3。

以下JPEG均为实际桌面窗口的原始捕获图像，没有拼接、重绘或更改运行数值。

| 截图 | 实际观察 |
| --- | --- |
| [01-base-loaded.jpg](01-base-loaded.jpg) | TDEBUG成功加载RANK23.EXE，程序入口IP=0000 |
| [02-base-computation-finished.jpg](02-base-computation-finished.jpg) | F4实际运行到退出前CS:0031，BX=0014、CX=0000、DI=0000 |
| [03-base-grade-memory.jpg](03-base-grade-memory.jpg) | 查看数据段中的原始10个成绩 |
| [04-base-grade-rank-bytes.jpg](04-base-grade-rank-bytes.jpg) | 实际成绩和名次数组，以字节显示 |
| [05-base-grade-rank-words.jpg](05-base-grade-rank-words.jpg) | 以Word显示，DS:0020前8个名次、DS:0030最后2个名次，完整为4、7、2、9、1、6、5、8、3、10 |
| [06-base-exit-code-0.jpg](06-base-exit-code-0.jpg) | 基础程序实际提示Terminated, exit code 0 |
| [07-show-ten-grades-ranks.jpg](07-show-ten-grades-ranks.jpg) | 直接运行SHOW23，完整显示10个成绩与对应名次，包含最后一行60对应10 |

基础程序内存窗口使用十六进制，000A表示十进制10。SHOW23成绩按讲义的两位数字显示，名次按两位十进制显示。基础程序的段地址随加载位置变化，截图中48AD不是固定参数。

报告建议选用05、06证明基础验证，07作为思考题2的最终结果截图。完整源码与运行记录见 [实验目录](../../../software/exp23/guide.md)。
