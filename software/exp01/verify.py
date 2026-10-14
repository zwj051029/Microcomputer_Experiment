"""生成完整补充验证程序，并解析 DOSBox 真实输出。只用 Python 标准库。"""
from pathlib import Path
import json
import re
import struct
import hashlib

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SRC = HERE / 'src'
RESULTS = HERE / 'results'
RUN = ROOT / 'runtime' / 'MASM'

def write_asm(name, text):
    data = text.replace('\r\n', '\n').replace('\n', '\r\n').encode('gbk')
    (SRC / name).write_bytes(data)
    (RUN / name).write_bytes(data)

def build():
    old = (SRC / 'CHK01.ASM').read_bytes().decode('gbk').replace('\r\n', '\n')
    names = re.findall(r'; [^\n]*：([A-Z0-9_]+)', old)
    assert len(names) == 41, names
    prefix, _ = old.split('MOV BX,1\nLEA DX,A1', 1)
    prefix = prefix.replace('RBUF DW 205 DUP (0)', 'SAVEDSS DW 0\nSAVEDSP DW 0\nJHIT DW 0\nRBUF DW 535 DUP (0)')
    prefix = prefix.replace('; 用教师工具验证指令、标志位和数据定义。', '; 指令系统必做题完整批量验证：输出真实寄存器、标志及内存。')
    lines = [prefix]
    def record(name, body, es=False):
        offset = len(names) * 10
        names.append(name)
        q = 'ES:' if es else ''
        lines.extend([f'; 实测项目：{name}\n{body}', 'PUSHF', f'POP WORD PTR {q}RBUF[{offset+8}]', f'MOV {q}RBUF[{offset}],AX', f'MOV {q}RBUF[{offset+2}],BX', f'MOV {q}RBUF[{offset+4}],CX', f'MOV {q}RBUF[{offset+6}],DX'])

    lines.append('''; 按第9页设置物理地址60000H、70000H处的实际内存
MOV AX,DS
MOV ES,AX
MOV SAVEDSS,SS
MOV SAVEDSP,SP
MOV AX,6000H
MOV DS,AX
MOV BYTE PTR DS:[0],12H
MOV BYTE PTR DS:[1],34H
MOV BYTE PTR DS:[2],56H
MOV BYTE PTR DS:[3],78H
MOV AX,7000H
MOV DS,AX
MOV BYTE PTR DS:[0],0ABH
MOV BYTE PTR DS:[1],0CDH
MOV BYTE PTR DS:[2],0EFH
MOV BYTE PTR DS:[3],0DH
MOV AX,6000H
MOV DS,AX
MOV AX,7000H
MOV SS,AX
MOV SP,0100H
MOV BX,0
MOV BP,0
MOV SI,2''')
    # MASM 5.00将纯常数[0000H]当成立即数；显式DS覆盖保证真正读内存。
    address_ops = ['MOV AX,BX','MOV AX,DS:[0000H]','MOV AL,DS:[0000H]','MOV AX,[BX]','MOV AL,[BX+1]','MOV AX,[BX+1]','MOV AL,[BX+2]','MOV AX,[BX+2]','MOV AX,[BX+SI]','MOV AX,[BP+SI]']
    for i, op in enumerate(address_ops, 1):
        record(f'ADDRESS_{i}', op, True)
    lines.append('''; 恢复DOS程序的数据段和栈，不改变已经记录的答案
MOV AX,ES:SAVEDSS
MOV SS,AX
MOV SP,ES:SAVEDSP
MOV AX,ES
MOV DS,AX''')
    operators = ['TYPE T1','TYPE T2','LENGTH T1','LENGTH T2','LENGTH T3','LENGTH T4','SIZE T2','SIZE T3']
    for i, expression in enumerate(operators, 1):
        record(f'OPERATOR_{i}', f'MOV AX,{expression}')
    comparisons = [('1F52','1F52'),('FF82','007F'),('58BA','020E'),('09A0','1E97'),('FF5C','FF8B'),('8AEA','FC29')]
    jumps = ['JB','JNB','JBE','JA','JL','JNL','JLE','JG']
    for i, (ax, bx) in enumerate(comparisons, 1):
        for j, jump in enumerate(jumps, 1):
            name = f'JUMP_{i}_{jump}'
            body = f'''MOV AX,0{ax}H
MOV BX,0{bx}H
MOV JHIT,0
CMP AX,BX
{jump} JT{i}_{j}
JMP JS{i}_{j}
JT{i}_{j}: MOV JHIT,1
JS{i}_{j}: MOV DX,JHIT'''
            record(name, body)
    assert len(names) == 107
    lines.append('''; DOS写标准输出，在运行批处理中重定向为原始二进制记录
MOV BX,1
LEA DX,A1
MOV CX,58
MOV AH,40H
INT 21H
LEA DX,META
MOV CX,22
MOV AH,40H
INT 21H
LEA DX,RBUF
MOV CX,1070
MOV AH,40H
INT 21H
MOV AX,4C00H
INT 21H
CODE ENDS
END START''')
    write_asm('ALL01.ASM', '\n'.join(lines) + '\n')
    (RESULTS / 'case-order.json').write_text(json.dumps(names, indent=2) + '\n', encoding='utf-8')
    write_asm('DIVERR.ASM', '''; 第11页原DIV BL实际异常验证，捕获0号中断后跳过故障指令
DATA SEGMENT
OLDVEC DD 0
OUTBUF DW 8 DUP(0)
DATA ENDS
STACK SEGMENT STACK
DW 128 DUP(0)
STACK ENDS
CODE SEGMENT
ASSUME CS:CODE,DS:DATA,SS:STACK
START:
MOV AX,DATA
MOV DS,AX
MOV AX,3500H
INT 21H
MOV WORD PTR OLDVEC,BX
MOV WORD PTR OLDVEC[2],ES
PUSH DS
MOV AX,CS
MOV DS,AX
MOV DX,OFFSET HANDLER
MOV AX,2500H
INT 21H
POP DS
MOV AX,1007H
MOV BL,09H
BAD_DIV: DIV BL
AFTER_DIV:
MOV OUTBUF[8],AX
MOV OUTBUF[10],OFFSET BAD_DIV
MOV OUTBUF[12],OFFSET AFTER_DIV
PUSH DS
LDS DX,OLDVEC
MOV AX,2500H
INT 21H
POP DS
MOV BX,1
LEA DX,OUTBUF
MOV CX,16
MOV AH,40H
INT 21H
MOV AX,4C00H
INT 21H
HANDLER:
PUSH BP
MOV BP,SP
INC OUTBUF[0]
MOV OUTBUF[2],AX
MOV OUTBUF[4],BX
MOV AX,SS:[BP+2]
MOV OUTBUF[6],AX
MOV WORD PTR SS:[BP+2],OFFSET AFTER_DIV
MOV AX,OUTBUF[2]
POP BP
IRET
CODE ENDS
END START
''')
    write_asm('RUN01.BAT', '''@echo off
masm ALL01; > A01ASM.LOG
if errorlevel 1 goto failed
link ALL01; > A01LINK.LOG
if errorlevel 1 goto failed
ALL01 > A01.BIN
if errorlevel 1 goto failed
masm DIVERR; > DEASM.LOG
if errorlevel 1 goto failed
link DIVERR; > DELINK.LOG
if errorlevel 1 goto failed
DIVERR > DE.BIN
if errorlevel 1 goto failed
echo EXIT_CODE_0 > A01RUN.LOG
goto done
:failed
echo RUN_FAILED > A01RUN.LOG
:done
''')
    print('生成 ALL01.ASM（107条记录）、DIVERR.ASM（真实除法异常）及 RUN01.BAT')

def parse():
    names = json.loads((RESULTS / 'case-order.json').read_text())
    data = (RUN / 'A01.BIN').read_bytes()
    assert len(data) == 1150, (len(data), data[:100])
    meta = struct.unpack('<11H', data[58:80])
    records = []
    for i, name in enumerate(names):
        ax,bx,cx,dx,flags = struct.unpack_from('<5H', data, 80+i*10)
        record = dict(case=name, AX=f'{ax:04X}', BX=f'{bx:04X}', CX=f'{cx:04X}', DX=f'{dx:04X}', FLAGS=f'{flags:04X}')
        record['observed_flags'] = {key: (flags >> bit) & 1 for key,bit in [('OF',11),('SF',7),('ZF',6),('AF',4),('PF',2),('CF',0)]}
        records.append(record)
    fault = struct.unpack('<8H', (RUN / 'DE.BIN').read_bytes())
    assert fault[0] == 1, fault
    by_name = {r['case']: r for r in records}
    for i,expected in enumerate(['0000','3412','12','3412','34','5634','56','7856','7856','0DEF'],1):
        observed = by_name[f'ADDRESS_{i}']['AX']
        if i in [3,5,7]:
            observed = observed[-2:]
        assert observed == expected, (i,observed,expected)
    assert by_name['DIV16_CORRECTED']['AX'] == '01C7'
    assert by_name['DIV16_CORRECTED']['DX'] == '0008'
    result = dict(environment=dict(MASM='5.00',LINK='3.60',DOSBox='0.74-3',cpu_core='normal'), notes=['全部寄存器值来自本次DOSBox实际执行后的二进制输出。','第1.1题已设置讲义给定的实际物理内存并执行全部十条指令。','条件跳转表已实际执行全部48个分支，DX=1表示跳转发生。','第1.3(4)原DIV BL已实际触发0号中断；验证程序捕获并恢复向量。','未初始化字节的本次观察值不等于确定初值。','AAM的CF/AF未定义；观察值仅适用于本次环境和前序状态。'], data_offsets=dict(A1=meta[0],A2=meta[1],A3=meta[2]), data_bytes_hex=data[:58].hex(' ').upper(), operators_meta=list(meta[3:]), divide_error=dict(interrupt_count=fault[0],AX_at_interrupt=f'{fault[1]:04X}',BX_at_interrupt=f'{fault[2]:04X}',saved_IP=f'{fault[3]:04X}',AX_after_handler=f'{fault[4]:04X}',DIV_offset=f'{fault[5]:04X}',next_offset=f'{fault[6]:04X}'), instruction_records=records, source_sha256={name:hashlib.sha256((SRC/name).read_bytes()).hexdigest() for name in ['ALL01.ASM','DIVERR.ASM']})
    (RESULTS / 'actual-results.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n',encoding='utf-8')
    (RESULTS / 'all01.bin').write_bytes(data)
    (RESULTS / 'divide-error.bin').write_bytes((RUN / 'DE.BIN').read_bytes())
    text = ['实际环境：MASM 5.00 / LINK 3.60 / DOSBox 0.74-3；normal核心', 'CASE AX BX CX DX FLAGS | OF SF ZF AF PF CF']
    for r in records:
        text.append(' '.join(str(r[k]) for k in ['case','AX','BX','CX','DX','FLAGS'])+' | '+' '.join(str(v) for v in r['observed_flags'].values()))
    text.extend(['数据区实际字节：'+result['data_bytes_hex'], '除法异常实际记录：'+json.dumps(result['divide_error'],ensure_ascii=False)])
    (RESULTS / 'actual-results.txt').write_text('\n'.join(text)+'\n',encoding='utf-8')
    for old,new in [('A01ASM.LOG','all01-assemble.txt'),('A01LINK.LOG','all01-link.txt'),('DEASM.LOG','divide-assemble.txt'),('DELINK.LOG','divide-link.txt'),('A01RUN.LOG','actual-exit.txt')]:
        (RESULTS/new).write_bytes((RUN/old).read_bytes())
    print(json.dumps(dict(records=len(records),divide_error=result['divide_error'],data_offsets=result['data_offsets'],AAM=[r for r in records if r['case'] in ['AAM_1','AAM_2']]),ensure_ascii=False,indent=2))

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 2 or sys.argv[1] not in ['build','parse']:
        raise SystemExit('用法：python verify.py build 或 python verify.py parse')
    {'build':build,'parse':parse}[sys.argv[1]]()
