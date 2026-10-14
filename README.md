# 微机原理与接口技术实验

本项目用于整理《微机原理与接口技术》课程的实验资料、8086汇编源程序、操作指导、运行结果与实验报告。软件部分已完成：指令系统实测答案、实验2.3基础程序与思考题2、真实运行记录及截图均已保存。最终打印PDF使用张文静（924110800235）自行截取的两张PNG；硬件实验3—6尚未开始。

## 软件实验最终材料

- [最终5页A4打印PDF](output/pdf/软件实验2.3_源码与运行结果_张文静_924110800235.pdf)
- [软件打印材料说明](reports/software/README.md)
- [学生自行截取的最终截图](reports/screenshots/exp23/student/README.md)
- [指令系统实测填空答案](software/exp01/answers.md)
- [实验2.3源码、实际结果与复现步骤](software/exp23/guide.md)

按老师最新说明，指令系统只填写纸质报告；第二部分完成实验2.3及选定的思考题2，打印完整源码和运行截图。

## 上传讲义

将实验讲义放入 [`materials/handouts/`](materials/handouts/README.md)，保留原文件名。PDF、Word、PPT 和图片均可。教师另行给出的任务说明放入 [`materials/requirements/`](materials/requirements/README.md)。

可以直接将文件复制到本地对应目录；在 GitHub 上打开对应目录后，也可以通过 **Add file → Upload files** 上传。若在网页上传，本地继续修改前先运行 `git pull --ff-only` 同步。

收到材料后，按“核对要求 → 补全讲义 → 编写程序 → 上机验证 → 整理报告”的顺序推进。

## 目录结构

```text
materials/                  教师提供的原始资料
  introduction/             实验简介
  handouts/                 实验讲义上传位置
  requirements/             补充要求上传位置
docs/                       环境、流程、范围和问题记录
software/
  exp01/                    指令系统实验
    src/                    需要的汇编源程序
    results/                运行记录
  exp23/                    实验 2.3：排序与名次
    src/                    讲义程序与选定思考题程序
    results/                输入、预期输出和实际结果
hardware/
  exp03/                    8253/8254 定时与计数
  exp04/                    8255 并行接口（一）
  exp05/                    8255 并行接口（二）
  exp06/                    8251 串行接口
tools/                      工具来源和版本说明
runtime/MASM/               DOSBox 编译和运行工作区
reports/
  software/                 软件实验报告
  hardware/                 硬件实验报告
  screenshots/              实际运行截图
output/pdf/                 最终可打印PDF
```

## 常用入口

- [必做题、填空与免做清单（逐页定位）](docs/required-checklist.md)
- [已整理的讲义照片与页码索引](materials/handouts/microcomputer-2026-10/README.md)
- [实验范围与免做清单](docs/scope.md)
- [实验进度](docs/progress.md)
- [环境配置记录](docs/environment.md)
- [实验操作流程](docs/workflow.md)
- [问题排查记录](docs/troubleshooting.md)
- [指令系统实验](software/exp01/guide.md)
- [实验 2.3：排序与名次](software/exp23/guide.md)
- [报告与截图要求](reports/README.md)

## 文件管理约定

- 原始资料保存在 `materials/`，讲义答案和操作说明写入对应实验的 `guide.md`。
- 源程序以实验目录内的 `src/` 为准；`runtime/MASM/` 中只放运行副本和生成文件。
- 项目文档使用UTF-8；课程汇编源码使用已实际验证的GBK/CRLF，工具为MASM 5.00、LINK 3.60、TDEBUG 3.00和DOSBox 0.74-3。
- 讲义、源程序、说明和实际截图纳入 Git；工具可执行文件、运行副本和编译产物不纳入 Git。
- 推导结果与实际运行结果分别记录，未运行的程序不标记为验证通过。
- 仓库设为 Private，用于个人课程学习与实验材料整理。
