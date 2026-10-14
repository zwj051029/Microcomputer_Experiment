; 实验2.3思考题2：显示十个成绩和对应名次
; 成绩保留讲义的88H等常量，拆分两位数字输出
; 名次是真正的二进制整数，以两位十进制显示

DATA SEGMENT
    GRADE DW 88H,75H,95H,63H,98H,78H,87H,73H,90H,60H
    COUNT EQU ($-GRADE)/2
    ORG 20H
    RANK DW 10 DUP(0)
    HEADER DB 'GRADE RANK',13,10,'$'
    GAP DB '    $'
    CRLF DB 13,10,'$'
DATA ENDS

STACK SEGMENT STACK
    STA DW 128 DUP(0)      ; 为子程序调用和DOS中断预留栈空间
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

    MOV DI,COUNT
    MOV BX,0
LOOP1:
    MOV AX,GRADE[BX]
    MOV CX,COUNT
    LEA SI,GRADE
NEXT:
    CMP AX,[SI]
    JA NO_COUNT
    INC WORD PTR RANK[BX]
NO_COUNT:
    ADD SI,2
    LOOP NEXT
    ADD BX,2
    DEC DI
    JNZ LOOP1

    LEA DX,HEADER
    MOV AH,09H
    INT 21H
    MOV BX,0
    MOV CX,COUNT
DISPLAY:
    MOV AX,GRADE[BX]
    CALL PRINT_GRADE
    LEA DX,GAP
    MOV AH,09H
    INT 21H
    MOV AX,RANK[BX]
    CALL PRINT_RANK
    LEA DX,CRLF
    MOV AH,09H
    INT 21H
    ADD BX,2
    LOOP DISPLAY

    MOV AX,4C00H
    INT 21H

PRINT_GRADE PROC NEAR
    PUSH AX
    PUSH BX
    PUSH CX
    PUSH DX
    MOV BL,AL             ; 保留原成绩的低字节
    MOV DL,BL
    MOV CL,4
    SHR DL,CL             ; 高半字节对应成绩的十位数字
    AND DL,0FH
    ADD DL,'0'
    MOV AH,02H
    INT 21H
    MOV DL,BL
    AND DL,0FH            ; 低半字节对应成绩的个位数字
    ADD DL,'0'
    MOV AH,02H
    INT 21H
    POP DX
    POP CX
    POP BX
    POP AX
    RET
PRINT_GRADE ENDP

PRINT_RANK PROC NEAR
    PUSH AX
    PUSH BX
    PUSH DX
    AAM                   ; AL除以10，AH为十位，AL为个位
    MOV BX,AX             ; 避免DOS输出修改AL而丢失个位
    MOV DL,BH
    ADD DL,'0'
    MOV AH,02H
    INT 21H
    MOV DL,BL
    ADD DL,'0'
    MOV AH,02H
    INT 21H
    POP DX
    POP BX
    POP AX
    RET
PRINT_RANK ENDP

CODE ENDS
END START
