; 实验2.3：计算十个学生的名次
; 成绩保持原来的排列顺序，名次存入对应的RANK元素

DATA SEGMENT
    GRADE DW 88H,75H,95H,63H,98H,78H,87H,73H,90H,60H
    COUNT EQU ($-GRADE)/2
    ORG 20H
    RANK DW 10 DUP(0)       ; 名次计数必须初始化为0
DATA ENDS

STACK SEGMENT STACK
    STA DB 20 DUP(20H)
    TOP EQU $-STA
STACK ENDS

CODE SEGMENT
    ASSUME CS:CODE,DS:DATA,SS:STACK
START:
    MOV AX,DATA
    MOV DS,AX
    MOV AX,STACK
    MOV SS,AX
    MOV SP,TOP
    MOV DI,COUNT           ; 外层循环次数
    MOV BX,0               ; 当前学生的字节偏移
LOOP1:
    MOV AX,GRADE[BX]       ; 读取当前学生成绩
    MOV CX,COUNT           ; 内层比较全部成绩
    LEA SI,GRADE           ; 每次从数组首地址开始比较
NEXT:
    CMP AX,[SI]
    JA NO_COUNT            ; 当前成绩较高，不累加名次
    INC WORD PTR RANK[BX]  ; 对方成绩大于或等于当前成绩，计数加1
NO_COUNT:
    ADD SI,2               ; 指向下一个字
    LOOP NEXT
    ADD BX,2               ; 处理下一个学生
    DEC DI
    JNZ LOOP1
    MOV AX,4C00H
    INT 21H
CODE ENDS
END START
