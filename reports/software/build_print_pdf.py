"""生成实验2.3打印材料：完整源码与学生自行截取的两张原始PNG。"""
from pathlib import Path
import hashlib
import json
import re

from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'software/exp23/src'
SCREENSHOTS = ROOT / 'reports/screenshots/exp23/student'
OUTPUT = ROOT / 'output/pdf'
QA = ROOT / 'runtime/print-pdf-qa'
NAME = '张文静'
NUMBER = '924110800235'
PDF = OUTPUT / f'软件实验2.3_源码与运行结果_{NAME}_{NUMBER}.pdf'
WIDTH, HEIGHT = A4
LEFT, RIGHT = 42, WIDTH-42

pdfmetrics.registerFont(TTFont('Chinese', r'C:\Windows\Fonts\simsun.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('ChineseBold',r'C:\Windows\Fonts\simhei.ttf'))
pdfmetrics.registerFont(TTFont('Code',r'C:\Windows\Fonts\consola.ttf'))

def measure_mixed(text,size):
    return sum(pdfmetrics.stringWidth(part,'Code' if part.isascii() else 'Chinese',size) for part in re.findall(r'[\x00-\x7f]+|[^\x00-\x7f]+',text))

def draw_mixed(c,text,x,y,size):
    for part in re.findall(r'[\x00-\x7f]+|[^\x00-\x7f]+',text):
        font='Code' if part.isascii() else 'Chinese'
        c.setFont(font,size)
        c.drawString(x,y,part)
        x+=pdfmetrics.stringWidth(part,font,size)

def chinese(c,text,x,y,size=10.5,bold=False):
    c.setFillColorRGB(0,0,0)
    c.setFont('ChineseBold' if bold else 'Chinese',size)
    c.drawString(x,y,text)

def header(c,section,page):
    chinese(c,'微机原理与接口技术 - 软件实验',LEFT,HEIGHT-35,12,bold=True)
    chinese(c,f'姓名：{NAME}    学号：{NUMBER}',LEFT,HEIGHT-54,10.5)
    c.setLineWidth(0.45)
    c.line(LEFT,HEIGHT-63,RIGHT,HEIGHT-63)
    chinese(c,section,LEFT,HEIGHT-83,12,bold=True)
    c.setFont('Chinese',9)
    c.drawRightString(RIGHT,25,f'第 {page} 页 / 共 5 页')
    c.setFont('Chinese',9)
    c.drawString(LEFT,25,'实验2.3：排序与名次')

def code_page(c,section,lines,page,first=False):
    header(c,section,page)
    y=HEIGHT-104
    if first:
        chinese(c,'源文件：RANK23.ASM；名次数组初始化为0。',LEFT,y,9.5)
        y-=20
    for line in lines:
        if not line.strip():
            y-=3.4
            continue
        assert measure_mixed(line,10)<=RIGHT-LEFT,(section,line)
        assert y>=42,(section,'代码超出页底',y,line)
        draw_mixed(c,line,LEFT,y,10)
        y-=11.2
    c.showPage()

def screenshot_page(c,section,image_path,page,explanations):
    header(c,section,page)
    with Image.open(image_path) as image:
        image_width,image_height=image.size
        assert image.format=='PNG'
    display_width=RIGHT-LEFT
    display_height=display_width*image_height/image_width
    top=HEIGHT-110
    c.drawImage(str(image_path),LEFT,top-display_height,width=display_width,height=display_height)
    y=top-display_height-22
    for line in explanations:
        chinese(c,line,LEFT,y,10)
        y-=19
    c.showPage()

def main():
    OUTPUT.mkdir(parents=True,exist_ok=True)
    QA.mkdir(parents=True,exist_ok=True)
    base=(SOURCE/'RANK23.ASM').read_bytes().decode('gbk').splitlines()
    show=(SOURCE/'SHOW23.ASM').read_bytes().decode('gbk').splitlines()
    split=show.index('PRINT_GRADE PROC NEAR')
    first_image=SCREENSHOTS/'01-exp23-base-rank.png'
    second_image=SCREENSHOTS/'02-exp23-show-grades-ranks.png'
    c=canvas.Canvas(str(PDF),pagesize=A4,pageCompression=1)
    c.setTitle(f'实验2.3源码与运行结果 - {NAME} - {NUMBER}')
    c.setAuthor(NAME)
    c.setSubject('实验2.3基础程序及思考题2：显示十个成绩和名次')
    code_page(c,'一、实验2.3基础程序：完整源代码',base,1,first=True)
    code_page(c,'二、思考题2：完整源代码（1/2）',show[:split],2)
    code_page(c,'二、思考题2：完整源代码（2/2）',show[split:],3)
    screenshot_page(c,'三、基础程序运行结果：成绩与名次数组',first_image,4,[
        'GRADE从DS:0000开始；RANK从DS:0020开始，每个元素占2字节。',
        '实际名次依次为：4、7、2、9、1、6、5、8、3、10。',
        'DS:0030中的000A为十六进制，表示十进制的第10名。'])
    screenshot_page(c,'四、思考题2运行结果：显示十个成绩和名次',second_image,5,[
        '成绩保持原顺序显示，十个成绩均有对应名次。',
        '名次采用两位十进制显示，最后一行60对应10。'])
    c.save()

    # 校验完整源码在PDF文本中全部出现，且姓名和学号准确。
    reader=PdfReader(str(PDF))
    assert len(reader.pages)==5
    texts=[page.extract_text() for page in reader.pages]
    for text in texts:
        assert NAME in text and NUMBER in text
    def squash(text):
        return re.sub(r'\s+','',text)
    for source,text in [(base,texts[0]),(show,texts[1]+texts[2])]:
        target=squash(text)
        for line in source:
            assert not line.strip() or squash(line) in target,('PDF中缺少源码',line)
    assert sum(len(page.images) for page in reader.pages)==2
    for page,image_path in [(reader.pages[3],first_image),(reader.pages[4],second_image)]:
        with Image.open(image_path) as original:
            embedded=page.images[0].image
            assert original.size==embedded.size
            assert original.convert('RGB').tobytes()==embedded.convert('RGB').tobytes(),image_path
    manifest=dict(pdf=str(PDF),pages=5,name=NAME,student_number=NUMBER,complete_source=True,embedded_images_pixel_identical=True,inputs={str(path.relative_to(ROOT)):hashlib.sha256(path.read_bytes()).hexdigest() for path in [SOURCE/'RANK23.ASM',SOURCE/'SHOW23.ASM',first_image,second_image]},pdf_sha256=hashlib.sha256(PDF.read_bytes()).hexdigest())
    (QA/'verification.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(manifest,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
