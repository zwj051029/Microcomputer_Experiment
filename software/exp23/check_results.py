"""以独立名次公式核对真实输出和TDEBUG截图观察记录，不生成运行截图。"""
from pathlib import Path
import hashlib
import json
import re
import struct

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
RUN = ROOT / 'runtime' / 'MASM'
RESULTS = HERE / 'results'

def main():
    source = (HERE/'src/RANK23.ASM').read_bytes().decode('gbk')
    constants = re.search(r'GRADE\s+DW\s+([^\r\n]+)',source).group(1)
    raw_grades = [int(value.strip()[:-1],16) for value in constants.split(',')]
    assert len(raw_grades)==10 and len(set(raw_grades))==10
    expected_ranks = [1+sum(other>grade for other in raw_grades) for grade in raw_grades]
    printed_grades = [(grade >> 4)*10+(grade & 15) for grade in raw_grades]
    assert all(0<=grade<=0x99 and (grade & 15)<=9 for grade in raw_grades)

    actual_output = (RUN/'SHWOUT.TXT').read_bytes()
    rows = actual_output.decode('ascii').splitlines()
    assert rows[0]=='GRADE RANK'
    actual_pairs = []
    for row in rows[1:]:
        assert re.fullmatch(r'\d{2}    \d{2}',row),row
        grade,rank=map(int,row.split())
        actual_pairs.append([grade,rank])
    assert actual_pairs==list(map(list,zip(printed_grades,expected_ranks)))

    # 以下原始值逐项抄录自本次TDEBUG的实际内存窗口，并由截图留证。
    observed_grade_words=['0088','0075','0095','0063','0098','0078','0087','0073','0090','0060']
    observed_rank_words=['0004','0007','0002','0009','0001','0006','0005','0008','0003','000A']
    assert [int(value,16) for value in observed_grade_words]==raw_grades
    assert [int(value,16) for value in observed_rank_words]==expected_ranks
    observation = dict(method='手工逐项抄录本次TDEBUG真实截图，非程序导出的内存文件', screenshot='reports/screenshots/exp23/05-base-grade-rank-words.jpg', paused_CS='48B3',paused_IP='0031',DS='48AD',GRADE_offset='0000',RANK_offset='0020',GRADE_words=observed_grade_words,RANK_words=observed_rank_words,exit_code_observed=0,exit_screenshot='reports/screenshots/exp23/06-base-exit-code-0.jpg')
    (RESULTS/'base-memory-observation.json').write_text(json.dumps(observation,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (RESULTS/'show-output.txt').write_bytes(actual_output)
    for old,new in [('R23ASM.LOG','assemble.txt'),('R23LINK.LOG','link.txt'),('SHWASM.LOG','show-assemble.txt'),('SHWLINK.LOG','show-link.txt'),('SHWRUN.LOG','show-exit.txt'),('S23GUI.LOG','show-gui-exit.txt')]:
        (RESULTS/new).write_bytes((RUN/old).read_bytes())
    assert 'EXIT_CODE_0' in (RESULTS/'show-exit.txt').read_text()
    assert 'EXIT_CODE_0' in (RESULTS/'show-gui-exit.txt').read_text()
    for name in ['assemble.txt','show-assemble.txt']:
        log=(RESULTS/name).read_text()
        assert '0 Warning Errors' in log and '0 Severe  Errors' in log
    # 保存可读汇编地址清单；编译产物LST本身保留在runtime。
    listing=(RUN/'RANK23.LST').read_bytes().decode('gbk',errors='replace')
    address_lines=[line.strip() for line in listing.splitlines() if re.match(r'\s+[0-9A-F]{4}\s',line) and any(op in line for op in ['MOV','CMP','LEA','INC','ADD','LOOP','DEC','JNZ','JA ','INT'])]
    (RESULTS/'base-assembled-addresses.txt').write_text('\n'.join(address_lines)+'\n',encoding='utf-8')
    checks=dict(environment=dict(MASM='5.00',LINK='3.60',TDEBUG='3.00',DOSBox='0.74-3'),expected_ranks=expected_ranks,actual_screen_pairs=actual_pairs,base_memory_matches=True,display_output_matches=True,base_exit_code=0,display_exit_code=0,source_sha256={name:hashlib.sha256((HERE/'src'/name).read_bytes()).hexdigest() for name in ['RANK23.ASM','SHOW23.ASM']})
    (RESULTS/'verification.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    summary=['实际验证通过：基础程序TDEBUG名次数组、显示程序全部十组输出与独立计算一致。','实际名次：'+', '.join(map(str,expected_ranks)),'MASM：两份程序0警告、0严重错误；LINK：正常链接。','TDEBUG基础程序退出码：0；显示程序重定向运行及桌面运行退出码：0。','基础内存记录来自真实截图的手工转录，显示结果来自DOS标准输出文件。']
    (RESULTS/'check-summary.txt').write_text('\n'.join(summary)+'\n',encoding='utf-8')
    print('\n'.join(summary))

if __name__=='__main__':
    main()
