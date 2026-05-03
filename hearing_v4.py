from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('JP',  '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'))
pdfmetrics.registerFont(TTFont('JPB', '/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf'))

W, H = A4
ML = 15*mm; MR = 15*mm; CW = W - ML - MR

C = {
    'dark':   colors.HexColor('#1c2b4a'),
    'blue':   colors.HexColor('#1a56a0'),
    'accent': colors.HexColor('#2563eb'),
    'red':    colors.HexColor('#dc2626'),
    'red_bg': colors.HexColor('#fff5f5'),
    'red_bd': colors.HexColor('#fca5a5'),
    'border': colors.HexColor('#cdd5e0'),
    'box':    colors.HexColor('#f7f9fc'),
    'acc_bg': colors.HexColor('#eef3ff'),
    'muted':  colors.HexColor('#6b7a99'),
    'text':   colors.HexColor('#1e293b'),
    'white':  colors.white,
}

def jp(c, b=False, s=9): c.setFont('JPB' if b else 'JP', s)

def field(c, x, y, label, w, h=8*mm, warn=False):
    """
    y = この要素ブロックの「上端」。
    ラベル(高さ4mm) → 隙間1.5mm → 入力箱(h)
    戻り値: 箱の下端（次の上端の起点）
    """
    LH, GAP = 4*mm, 1.5*mm
    label_y = y - LH          # ラベルのベースライン（上端から4mm下）
    box_y   = y - LH - GAP - h  # 箱の下辺

    jp(c, s=7.5); c.setFillColor(C['muted'])
    c.drawString(x, label_y, label)

    if warn:
        c.setFillColor(C['red_bg']); c.setStrokeColor(C['red_bd']); c.setLineWidth(1)
    else:
        c.setFillColor(C['box']); c.setStrokeColor(C['border']); c.setLineWidth(0.5)
    c.roundRect(x, box_y, w, h, 2, fill=1, stroke=1)
    return box_y  # 箱の下辺を返す

def must_field(c, x, y, label, w, h=8*mm):
    LH, GAP = 4*mm, 1.5*mm
    bw = 9*mm
    label_y = y - LH
    box_y   = y - LH - GAP - h

    c.setFillColor(C['red'])
    c.roundRect(x, label_y, bw, LH - 0.5, 1.5, fill=1, stroke=0)
    jp(c, b=True, s=6.5); c.setFillColor(C['white'])
    c.drawCentredString(x + bw/2, label_y + 1, '必須')
    jp(c, s=7.5); c.setFillColor(C['red'])
    c.drawString(x + bw + 2, label_y, label)

    c.setFillColor(C['red_bg']); c.setStrokeColor(C['red_bd']); c.setLineWidth(1)
    c.roundRect(x, box_y, w, h, 2, fill=1, stroke=1)
    return box_y

def checks(c, x, y, label, opts, lw=26*mm):
    jp(c, s=8.5); c.setFillColor(C['text'])
    c.drawString(x, y, label)
    ox = x + lw
    for opt in opts:
        c.setFillColor(C['box']); c.setStrokeColor(C['border']); c.setLineWidth(0.5)
        c.roundRect(ox, y - 0.5, 3.5*mm, 3.5*mm, 1, fill=1, stroke=1)
        jp(c, s=8.5); c.setFillColor(C['text'])
        c.drawString(ox + 4.5*mm, y, opt)
        ox += (len(opt) * 2.6 + 11) * mm

def weekdays(c, x, y):
    jp(c, s=8.5); c.setFillColor(C['text'])
    c.drawString(x, y, '希望曜日')
    dx = x + 26*mm
    for d in ['月','火','水','木','金','土','日','祝']:
        c.setFillColor(C['box']); c.setStrokeColor(C['border']); c.setLineWidth(0.5)
        c.roundRect(dx, y - 0.5, 3.5*mm, 3.5*mm, 1, fill=1, stroke=1)
        jp(c, s=8.5); c.setFillColor(C['text'])
        c.drawString(dx + 4.5*mm, y, d)
        dx += 11*mm

def sec(c, y, title, color='dark'):
    HH = 9*mm
    c.setFillColor(C[color])
    c.roundRect(ML, y - HH, CW, HH, 3, fill=1, stroke=0)
    jp(c, b=True, s=10); c.setFillColor(C['white'])
    c.drawString(ML + 4*mm, y - HH + 2.5*mm, title)
    return y - HH

def divider(c, y):
    c.setStrokeColor(C['border']); c.setLineWidth(0.4)
    c.line(ML, y, W - MR, y)

def sublabel(c, x, y, text):
    jp(c, b=True, s=8.5); c.setFillColor(C['muted'])
    c.drawString(x, y, text)

def rating(c, x, y, label, n=5):
    jp(c, s=8.5); c.setFillColor(C['text'])
    c.drawString(x, y, label)
    bx = x + 28*mm
    for i in range(n):
        c.setFillColor(C['acc_bg']); c.setStrokeColor(C['accent']); c.setLineWidth(0.6)
        c.roundRect(bx + i*8*mm, y - 1, 7*mm, 4.5*mm, 2, fill=1, stroke=1)
        jp(c, b=True, s=8); c.setFillColor(C['accent'])
        c.drawCentredString(bx + i*8*mm + 3.5*mm, y + 0.5, str(i+1))

def page_header(c, label):
    c.setFillColor(C['dark']); c.rect(0, H-22*mm, W, 22*mm, fill=1, stroke=0)
    c.setFillColor(C['accent']); c.rect(0, H-23.5*mm, W, 1.5*mm, fill=1, stroke=0)
    jp(c, b=True, s=14); c.setFillColor(C['white'])
    c.drawString(ML, H-13.5*mm, 'ハウスクリーニング　面接ヒアリングシート')
    jp(c, s=8); c.setFillColor(colors.HexColor('#9fb3cc'))
    c.drawRightString(W-MR, H-13.5*mm, f'面接日：　　年　月　日　担当者：＿＿＿＿＿　{label}')

def page_footer(c):
    c.setStrokeColor(C['border']); c.setLineWidth(0.4)
    c.line(ML, 12*mm, W-MR, 12*mm)
    jp(c, s=7); c.setFillColor(C['muted'])
    c.drawCentredString(W/2, 8*mm, '本シートは採用管理の内部資料です。取り扱いにご注意ください。')

cv = canvas.Canvas('/home/claude/hearing_v4.pdf', pagesize=A4)

# ═══════════════ PAGE 1 ═══════════════
page_header(cv, '1 / 2')
y = H - 26*mm
y = sec(cv, y, '▶  面接前　｜　応募情報から事前に記入') - 5*mm

# 氏名 / 年齢 / 性別（同じ行なのでyは共通）
row_y = y
bot = field(cv, ML, row_y, '氏名（フリガナ）', 90*mm)
field(cv, ML+93*mm, row_y, '年齢', 24*mm)
field(cv, ML+120*mm, row_y, '性別', 47*mm)
y = bot - 5*mm

row_y = y
bot = field(cv, ML, row_y, '居住地（市区町村）', 78*mm)
field(cv, ML+81*mm, row_y, '最寄り駅・路線', 86*mm)
y = bot - 5*mm

row_y = y
bot = field(cv, ML, row_y, '電話番号', 72*mm)
field(cv, ML+75*mm, row_y, 'メールアドレス', 92*mm)
y = bot - 5*mm

y = field(cv, ML, y, '応募媒体', CW) - 9*mm

divider(cv, y); y -= 7*mm
sublabel(cv, ML, y, '就業条件'); y -= 8*mm

checks(cv, ML, y, '希望雇用形態', ['正社員', 'パート・アルバイト', '業務委託']); y -= 9*mm
checks(cv, ML, y, '希望勤務日数', ['週2日', '週3日', '週4日', '週5日', '応相談']); y -= 9*mm
weekdays(cv, ML, y); y -= 9*mm
checks(cv, ML, y, '希望時間帯', ['午前のみ', '午後のみ', 'フルタイム', '応相談']); y -= 11*mm

y = field(cv, ML, y, '希望給与（目安）', 85*mm) - 5*mm

page_footer(cv)
cv.showPage()

# ═══════════════ PAGE 2 ═══════════════
page_header(cv, '2 / 2')
y = H - 26*mm
y = sec(cv, y, '▶  面接中　｜　担当者が直接確認・記入', color='blue') - 5*mm

y = field(cv, ML, y, '就業可能開始日', 85*mm) - 9*mm

divider(cv, y); y -= 7*mm
sublabel(cv, ML, y, '経験・スキル'); y -= 8*mm

checks(cv, ML, y, 'クリーニング経験', ['あり', 'なし']); y -= 9*mm
y = field(cv, ML, y, '経験年数', 30*mm) - 5*mm

jp(cv, s=8.5); cv.setFillColor(C['text'])
cv.drawString(ML, y, '経験種別')
tasks = ['エアコン','浴室・水回り','キッチン','床ワックス','ガラス','外壁・高所','遺品整理','その他']
tx = ML + 22*mm
for i, t in enumerate(tasks):
    if i == 4:
        tx = ML + 22*mm; y -= 8*mm
    cv.setFillColor(C['box']); cv.setStrokeColor(C['border']); cv.setLineWidth(0.5)
    cv.roundRect(tx, y - 0.5, 3.5*mm, 3.5*mm, 1, fill=1, stroke=1)
    jp(cv, s=8.5); cv.setFillColor(C['text'])
    cv.drawString(tx + 4.5*mm, y, t)
    tx += (len(t)*2.6+10)*mm
y -= 9*mm

y = field(cv, ML, y, '保有資格', CW) - 9*mm

divider(cv, y); y -= 7*mm
sublabel(cv, ML, y, '移動手段・健康'); y -= 9*mm

y = must_field(cv, ML, y, '自動車免許の有無・種別（AT限定 / MT / なし）', CW) - 5*mm
checks(cv, ML, y, '車の持ち込み', ['可', '不可', '要相談']); y -= 9*mm
checks(cv, ML, y, 'バイク・自転車', ['バイクあり', '自転車あり', 'なし']); y -= 9*mm

checks(cv, ML, y, '腰痛など持病', ['なし', 'あり']); y -= 9*mm
y = field(cv, ML, y, '詳細（ありの場合）', CW) - 5*mm

divider(cv, y); y -= 7*mm
sublabel(cv, ML, y, '志望動機・背景'); y -= 8*mm

y = field(cv, ML, y, '前職・業種', CW) - 5*mm
y = field(cv, ML, y, '離職理由', CW, h=17*mm) - 5*mm
y = field(cv, ML, y, '志望動機', CW, h=17*mm) - 9*mm

divider(cv, y); y -= 7*mm

# 担当者評価
HH = 9*mm
cv.setFillColor(C['acc_bg'])
cv.roundRect(ML, y-HH, CW, HH, 3, fill=1, stroke=0)
cv.setStrokeColor(C['accent']); cv.setLineWidth(0.8)
cv.roundRect(ML, y-HH, CW, HH, 3, fill=0, stroke=1)
jp(cv, b=True, s=10); cv.setFillColor(C['accent'])
cv.drawString(ML+4*mm, y-HH+2.5*mm, '▶  担当者評価（内部記入）')
y = y - HH - 7*mm

rating(cv, ML, y, '第一印象・清潔感')
rating(cv, ML+90*mm, y, 'コミュニケーション'); y -= 9*mm
rating(cv, ML, y, '仕事への意欲')
rating(cv, ML+90*mm, y, '定着見込み'); y -= 10*mm
checks(cv, ML, y, '採用判定', ['◎ 即採用', '○ 採用', '△ 保留', '× 不採用']); y -= 10*mm
field(cv, ML, y, '担当者コメント（懸念点・特記事項）', CW, h=20*mm)

page_footer(cv)
cv.save()
print('OK')
