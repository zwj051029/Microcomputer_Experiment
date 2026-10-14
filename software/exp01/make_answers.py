"""仅从本次实际运行记录生成逐页答案，不使用预填结果表。"""
from pathlib import Path
import json
import struct
here = Path(__file__).resolve().parent
result = json.loads((here/'results/actual-results.json').read_text(encoding='utf-8'))
records = {r['case']: r for r in result['instruction_records']}
lines = ['# 指令系统必做题：实际运行答案', '', '验证日期：2026-10-14。环境：课程 MASM 5.00、LINK 3.60、DOSBox 0.74-3（normal 核心）。', '', '本文的寄存器数值、标志位观察值、分支结果和数据区字节均从本次实际运行的二进制记录生成。完整记录见 [actual-results.json](results/actual-results.json) 和 [actual-results.txt](results/actual-results.txt)，真实运行截图见 [截图索引](../../reports/screenshots/instructions/README.md)。', '', '数值带 H 表示十六进制；标志位为 0/1。免做题不列入答案。']
def table(headers, rows):
    lines.extend(['', '| '+' | '.join(headers)+' |', '| '+' | '.join(['---']*len(headers))+' |'])
    lines.extend('| '+' | '.join(map(str,row))+' |' for row in rows)
    lines.append('')
def flags_table(cases, reg):
    table(['项目',reg,'OF','SF','ZF','AF','PF','CF'], [[label,(records[name]['AX'][-2:] if reg=='AL' else records[name][reg])+'H']+list(records[name]['observed_flags'].values()) for label,name in cases])
lines.extend(['', '## 第 9 页：1.1（1）寻址方式'])
ops=['MOV AX,BX','MOV AX,[0000H]','MOV AL,[0000H]','MOV AX,[BX]','MOV AL,[BX+1]','MOV AX,[BX+1]','MOV AL,[BX+2]','MOV AX,[BX+2]','MOV AX,[BX+SI]','MOV AX,[BP+SI]']
table(['顺序','讲义指令','填写结果'],[[i,op,('AL='+records[f'ADDRESS_{i}']['AX'][-2:] if i in [3,5,7] else 'AX='+records[f'ADDRESS_{i}']['AX'])+'H'] for i,op in enumerate(ops,1)])
lines.extend(['测试实际写入讲义指定的 60000H、70000H 物理内存，并设置 DS=6000H、SS=7000H、BX=BP=0、SI=2。MASM 5.00 中纯常数 `[0000H]` 会被解释成立即数，源文件将这两条指令写成 `MOV AX,DS:[0000H]`、`MOV AL,DS:[0000H]`，保证真正按讲义题意读内存。BP 寻址默认使用 SS。', '', '## 第 10 页：1.2（1）算术运算', '', '主表对应每次恢复 AL=76H，并显式 CLC，即初始 CF=0。讲义未规定 ADC、SBB 的初始 CF，因此不能把不同初始条件的结果混写。'])
flags_table([('ADD','ADD_CF0'),('ADC，初始CF=0','ADC_CF0'),('SUB','SUB_CF0'),('SBB，初始CF=0','SBB_CF0')],'AL')
lines.append('若运行前 CF=1，另外两项实际结果如下；例如沿用 ADD 或 SUB 执行后的 CF=1 再运行时，应采用这一组。')
flags_table([('ADC，初始CF=1','ADC_CF1'),('SBB，初始CF=1','SBB_CF1')],'AL')
lines.extend(['## 第 11 页：1.3 乘除法'])
table(['小题','填写结果'],[['（1）MUL BL', 'AX='+records['MUL8']['AX']+'H；CF='+str(records['MUL8']['observed_flags']['CF'])+'；OF='+str(records['MUL8']['observed_flags']['OF'])],['（3）MUL BX','DX='+records['MUL16']['DX']+'H；AX='+records['MUL16']['AX']+'H；CF='+str(records['MUL16']['observed_flags']['CF'])+'；OF='+str(records['MUL16']['observed_flags']['OF'])]])
fault=result['divide_error']
lines.extend(['**（4）原 DIV BL：AX 栏填写“除法溢出，未得到有效商和余数”。**', '', f'实际触发 0 号中断 {fault["interrupt_count"]} 次，异常入口记录 AX={fault["AX_at_interrupt"]}H。这个 AX 是故障时保留的操作数，不是有效运算结果。', '', '原因：1007H÷09H 的商为 01C7H（十进制455），大于8位商 AL 能容纳的最大值 FFH，因此产生除法异常。', '', '修改方法：改用16位除法，先 `MOV DX,0`，用 `MOV BX,0009H` 设置16位除数，再执行 `DIV BX`。', '', '修改后实际结果：AX='+records['DIV16_CORRECTED']['AX']+'H（商），DX='+records['DIV16_CORRECTED']['DX']+'H（余数）。完整原异常捕获程序见 src/DIVERR.ASM；完整修正测试包含在 src/ALL01.ASM。', '', '## 第 11—12 页：1.4 十进制调整'])
table(['小题','调整前/中间结果','调整后结果','CF','AF'],[
['（1）DAA','AL='+records['DAA_ADD']['AX'][-2:]+'H','AL='+records['DAA']['AX'][-2:]+'H',records['DAA']['observed_flags']['CF'],records['DAA']['observed_flags']['AF']],
['（2）AAA','AL='+records['AAA_ADD']['AX'][-2:]+'H','AL='+records['AAA']['AX'][-2:]+'H',records['AAA']['observed_flags']['CF'],records['AAA']['observed_flags']['AF']],
['（3）DAS','AL='+records['DAS_SUB']['AX'][-2:]+'H','AL='+records['DAS']['AX'][-2:]+'H',records['DAS']['observed_flags']['CF'],records['DAS']['observed_flags']['AF']],
['（4）AAM','MUL后AX='+records['AAM_MUL']['AX']+'H','AAM后AX='+records['AAM_1']['AX']+'H',str(records['AAM_1']['observed_flags']['CF'])+'（本次观察）',str(records['AAM_1']['observed_flags']['AF'])+'（本次观察）'],
['（5）AAD、DIV、AAM','AAD后AX='+records['AAD']['AX']+'H；DIV后AX='+records['DIV_AFTER_AAD']['AX']+'H','AAM后AX='+records['AAM_2']['AX']+'H',str(records['AAM_2']['observed_flags']['CF'])+'（本次观察）',str(records['AAM_2']['observed_flags']['AF'])+'（本次观察）']])
lines.extend(['AAM 的 CF、AF 在体系结构上未定义。本次 DOSBox 两处均观察到 CF=0、AF=0；若老师要求填实际观察值，可填0并旁注“未定义，本次实测为0”，不能当成固定规律。依据：[Intel 指令参考手册 AAM 的 Flags Affected](https://cdrdv2-public.intel.com/819712/253666-sdm-vol-2a.pdf)。', '', '## 第 13 页：1.6（1）（2）单次移位'])
table(['原AL','指令','AL','OF','SF','ZF','PF','CF'],[[original,op,records[name]['AX'][-2:]+'H']+[records[name]['observed_flags'][k] for k in ['OF','SF','ZF','PF','CF']] for original,op,name in [('56H','SHL AL,1','SHL_AL_56'),('56H','SHR AL,1','SHR_AL_56'),('87H','SHL AL,1','SHL_AL_87'),('87H','SHR AL,1','SHR_AL_87')]])
lines.extend(['## 第 13 页：1.6（3）', '', '每项重新设置 DX=87E9H、CL=3、CF=1（STC），不是接着上一行继续移位。'])
shiftops=['SHR DX,1','SAR DX,1','SAR DX,CL','SHL DX,CL','SHL DL,1','ROR DX,CL','ROL DX,CL','RCL DX,CL','RCR DX,CL','RCR DL,CL']
table(['指令','DX','CF'],[[op,records[f'SHIFT_{i}']['DX']+'H',records[f'SHIFT_{i}']['observed_flags']['CF']] for i,op in enumerate(shiftops,1)])
lines.extend(['## 第 14 页：1.7（1）LOOP'])
table(['AX','BX','CX','DX'],[[records['LOOP'][k]+'H' for k in ['AX','BX','CX','DX']]])
lines.extend(['## 第 14 页：1.7（2）条件转移', '', '✓表示实际执行了跳转；—表示未跳转。每项独立执行 CMP 和对应 Jxx，原始记录中的 DX=1表示跳转发生。'])
jumps=['JB','JNB','JBE','JA','JL','JNL','JLE','JG']
table(['AX','BX']+jumps,[[records[f'CMP_{i}']['AX']+'H',records[f'CMP_{i}']['BX']+'H']+['✓' if records[f'JUMP_{i}_{j}']['DX']=='0001' else '—' for j in jumps] for i in range(1,7)])
lines.extend(['## 第 15—16 页：1.9（1）数据定义', '', '下列按地址递增、每格一个字节填写，均为十六进制。`?` 表示未初始化，不能填写为固定00；原始运行记录保留了它们本次观察到的字节。'])
memory=bytes.fromhex(result['data_bytes_hex'])
unknown={7,14,16,23,42,43}
for label,start,end in [('A1',0,24),('A2',24,52),('A3',52,58)]:
    lines.extend(['', f'**{label}：分配 {end-start} 字节。**', '', '```text', ' '.join('?' if i in unknown else f'{memory[i]:02X}' for i in range(start,end)), '```'])
a3words=struct.unpack('<3H',memory[52:58])
lines.extend(['', 'A3 三个字的实际值：'+ '、'.join(f'{value:04X}H' for value in a3words)+'。本程序 A1 偏移0000H、A2偏移0018H、A3偏移0034H；MASM 5.00 在该DW语句的第二个元素求值时，$为0036H，所以$+6为003CH。', '', '**“总结 DB、DW 数据定义的特点”可填写：** DB定义字节数据，每个数值元素占1字节，字符串按字符顺序存放；DW定义字数据，每个元素占2字节，低字节存于低地址、高字节存于高地址。DUP重复分配数据，?只预留空间而不指定初值。', '', '## 第 16 页：1.9（3）TYPE、LENGTH、SIZE'])
exprs=['TYPE A1','TYPE A2','LENGTH A1','LENGTH A2','LENGTH A3','LENGTH A4','SIZE A2','SIZE A3']
table(['顺序','指令','AX'],[[i,'MOV AX,'+expr,records[f'OPERATOR_{i}']['AX']+'H'] for i,expr in enumerate(exprs,1)])
lines.extend(['源码中为避免与1.9（1）的A1/A2/A3重名，将本小题的A1/A2/A3/A4分别命名为T1/T2/T3/T4，定义完全对应讲义。LENGTH使用课程MASM 5.00的旧式运算符规则，A4的LENGTH为1，并不等于字符串总字节数6。', '', '## 免做范围', '', '1.1（2）、1.2（2）、1.3（2）、1.5全部、1.7（1）的LOOPZ/LOOPNZ、1.8全部、1.9（2）。'])
(here/'answers.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('逐页答案已依据实际记录生成：software/exp01/answers.md')
