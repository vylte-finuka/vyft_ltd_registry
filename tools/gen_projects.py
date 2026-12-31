#!/usr/bin/env python3
# ___ Vyft Ltd ___ (c) 2026
"""Écrit les fichiers communs des jeux (manifeste, cycle de vie, droits, langues, images).

    python tools/gen_projects.py <ShiCalculator.marep servant de modèle>

Seuls les base/TemplateView.mara sont écrits à la main.
"""
import re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = Path(__file__).resolve().parents[1] / "sources"
MODEL = Path(sys.argv[1])
APPS = {
    "ShiTicTacToe": ("Tic Tac Toe", "0x336FB7C9", "Tic-tac-toe on a 3 x 3 grid, against Slura or with two players."),
    "ShiBlocks": ("Blocks", "0x33D36FB3", "Falling blocks: fill rows to clear them. Ten rows raise the speed."),
    "ShiMahjong": ("Mahjong", "0x3359DAA2", "Mahjong solitaire: remove matching free tiles. Every deal can be solved."),
}
LANGS = ["en-US", "fr-FR", "ko-KR", "zh-CN", "zh-MO", "zh-TW"]
# texte : fr, ko, chinois simplifié, chinois traditionnel
T = {
    "Tic Tac Toe": ("Morpion", "틱택토", "井字棋", "井字棋"),
    "Against Slura": ("Contre Slura", "Slura와 대결", "对战 Slura", "對戰 Slura"),
    "Two players": ("Deux joueurs", "2인용", "双人", "雙人"),
    "Your turn": ("À vous de jouer", "내 차례", "轮到你了", "輪到你了"),
    "Slura is thinking…": ("Slura réfléchit…", "Slura가 생각 중…", "Slura 思考中…", "Slura 思考中…"),
    "Cross plays": ("Croix joue", "X 차례", "叉方走棋", "叉方走棋"),
    "Circle plays": ("Rond joue", "O 차례", "圈方走棋", "圈方走棋"),
    "It's a draw.": ("Match nul.", "무승부입니다.", "平局。", "平手。"),
    "You win!": ("Vous avez gagné !", "이겼습니다!", "你赢了！", "你贏了！"),
    "Slura wins!": ("Slura a gagné !", "Slura가 이겼습니다!", "Slura 赢了！", "Slura 贏了！"),
    "Cross wins!": ("Croix a gagné !", "X 승리!", "叉方获胜！", "叉方獲勝！"),
    "Circle wins!": ("Rond a gagné !", "O 승리!", "圈方获胜！", "圈方獲勝！"),
    "You": ("Vous", "나", "你", "你"),
    "Cross": ("Croix", "X", "叉", "叉"),
    "Circle": ("Rond", "O", "圈", "圈"),
    "Draws": ("Nuls", "무승부", "平局", "平手"),
    "Score": ("Score", "점수", "得分", "得分"),
    "New round": ("Nouvelle manche", "새 라운드", "新一局", "新一局"),
    "Blocks": ("Blocs", "블록", "方块", "方塊"),
    "New game": ("Nouvelle partie", "새 게임", "新游戏", "新遊戲"),
    "Pause": ("Pause", "일시정지", "暂停", "暫停"),
    "Resume": ("Reprendre", "계속하기", "继续", "繼續"),
    "Paused": ("En pause", "일시정지됨", "已暂停", "已暫停"),
    "Game over": ("Partie terminée", "게임 오버", "游戏结束", "遊戲結束"),
    "Press Enter or New game to start.": ("Entrée ou Nouvelle partie pour jouer.", "Enter 또는 새 게임을 누르세요.", "按回车或新游戏开始。", "按 Enter 或新遊戲開始。"),
    "Next": ("Suivante", "다음", "下一个", "下一個"),
    "Lines": ("Rangées", "줄", "行数", "行數"),
    "Level": ("Niveau", "레벨", "等级", "等級"),
    "Best": ("Record", "최고 기록", "最高分", "最高分"),
    "Mahjong": ("Mahjong", "마작", "麻将", "麻將"),
    "Hint": ("Indice", "힌트", "提示", "提示"),
    "Undo": ("Annuler", "실행 취소", "撤销", "復原"),
    "Shuffle": ("Mélanger", "섞기", "洗牌", "洗牌"),
    "{} tiles left": ("{} tuiles restantes", "남은 패 {}개", "剩余 {} 张牌", "剩餘 {} 張牌"),
    "No more pairs: shuffle or undo.": ("Plus de paire : mélangez ou annulez.", "남은 짝이 없습니다. 섞거나 취소하세요.", "没有可消的对子：请洗牌或撤销。", "沒有可消的對子：請洗牌或復原。"),
}
COL = {"fr-FR": 0, "ko-KR": 1, "zh-CN": 2, "zh-MO": 3, "zh-TW": 3}
FONT = "C:/Windows/Fonts/seguisb.ttf"
CJK = "C:/Windows/Fonts/msyhbd.ttc"


def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8", newline="\n")


def icon(name, size=512):
    """Icône grise hachurée, dans l'esprit de celles de ShiUI."""
    mask = Image.new("L", (512, 512), 0)
    d = ImageDraw.Draw(mask)
    if name == "ShiTicTacToe":
        for a in (206, 306):
            d.rounded_rectangle((a - 9, 110, a + 9, 402), 9, fill=255)
            d.rounded_rectangle((110, a - 9, 402, a + 9), 9, fill=255)
        d.ellipse((120, 120, 188, 188), outline=255, width=17)
        d.line((226, 226, 286, 286), fill=255, width=19); d.line((286, 226, 226, 286), fill=255, width=19)
        d.ellipse((324, 324, 392, 392), outline=255, width=17)
    elif name == "ShiBlocks":
        for x, y in ((1, 0), (0, 1), (1, 1), (2, 1), (0, 2), (2, 2), (3, 2), (0, 3), (1, 3), (3, 3)):
            d.rounded_rectangle((116 + x * 72, 112 + y * 72, 180 + x * 72, 176 + y * 72), 14, fill=255)
    else:
        d.rounded_rectangle((150, 96, 362, 416), 38, fill=255)
        for x, y in ((206, 166), (306, 166), (256, 256), (206, 346), (306, 346)):
            d.ellipse((x - 28, y - 28, x + 28, y + 28), fill=0)
            d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=255)
    hatch = Image.new("L", (512, 512), 150)
    h = ImageDraw.Draw(hatch)
    for i in range(-512, 1024, 13):
        h.line((i, 512, i + 512, 0), fill=205, width=4)
    out = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    out.paste(Image.merge("RGBA", (hatch, hatch, hatch, mask)), (0, 0))
    return out.resize((size, size), Image.LANCZOS)


def tile(k):
    """Figure k (0–27) : ronds 1–9, bambous 1–9, caractères 1–9, dragon rouge."""
    W, H = 456, 612
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 18, W - 4, H - 4), 54, fill=(122, 150, 140, 255))
    d.rounded_rectangle((6, 8, W - 18, H - 24), 54, fill=(206, 214, 204, 255))
    d.rounded_rectangle((6, 6, W - 22, H - 32), 54, fill=(250, 248, 240, 255))
    cx, cy = (W - 16) // 2, (H - 26) // 2
    red, green, blue = (190, 62, 62, 255), (44, 128, 92, 255), (52, 92, 150, 255)
    n = k % 9 + 1
    rows = {1: [1], 2: [1, 1], 3: [1, 1, 1], 4: [2, 2], 5: [2, 1, 2], 6: [2, 2, 2], 7: [2, 3, 2], 8: [3, 2, 3], 9: [3, 3, 3]}[n]
    if k < 18:
        dots = k < 9
        rh = 168 if len(rows) == 3 else 220
        for r, c in enumerate(rows):
            y = cy + (r - (len(rows) - 1) / 2) * rh
            for i in range(c):
                x = cx + (i - (c - 1) / 2) * 126
                col = (blue, red, green)[(r + i) % 3] if dots else (red if n in (1, 5, 9) and r == len(rows) // 2 and i == c // 2 else green)
                if dots:
                    R = 118 if n == 1 else 54
                    d.ellipse((x - R, y - R, x + R, y + R), fill=col)
                    d.ellipse((x - R * .62, y - R * .62, x + R * .62, y + R * .62), fill=(250, 248, 240, 255))
                    d.ellipse((x - R * .34, y - R * .34, x + R * .34, y + R * .34), fill=col)
                else:
                    w, h = (34, 190) if n == 1 else (21, 66 if len(rows) == 3 else 90)
                    d.rounded_rectangle((x - w, y - h, x + w, y + h), w, fill=col)
                    d.rounded_rectangle((x - w - 8, y - 8, x + w + 8, y + 8), 8, fill=col)
                    d.line((x, y - h + 24, x, y + h - 24), fill=(250, 248, 240, 150), width=7)
    elif k < 27:
        d.text((cx, cy - 128), str(n), font=ImageFont.truetype(FONT, 250), fill=blue, anchor="mm")
        d.text((cx, cy + 124), "萬", font=ImageFont.truetype(CJK, 226), fill=red, anchor="mm")
    else:
        d.text((cx, cy), "中", font=ImageFont.truetype(CJK, 370), fill=red, anchor="mm")
    return im.resize((152, 204), Image.LANCZOS)


def mark(cross):
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if cross:
        for a, b in (((290, 290), (734, 734)), ((734, 290), (290, 734))):
            d.line((*a, *b), fill=(111, 183, 201, 255), width=104)
            for p in (a, b):
                d.ellipse((p[0] - 52, p[1] - 52, p[0] + 52, p[1] + 52), fill=(111, 183, 201, 255))
    else:
        d.ellipse((232, 232, 792, 792), outline=(240, 176, 74, 255), width=104)
    return im.resize((256, 256), Image.LANCZOS)


for app, (title, color, desc) in APPS.items():
    p, low = SRC / (app + ".marep"), app.lower()
    y = (MODEL / "Maraset.yaml").read_text(encoding="utf-8-sig")
    y = y.replace("ShiCalculator", app).replace("shicalculator", low).replace('"Calculator"', '"%s"' % title).replace('"Calculator|', '"%s|' % title)
    y = re.sub(r"  version: .*", "  version: 1.0.0", y, count=1)
    y = re.sub(r"\n    # Icône ShiUI.*?(?=\n    dock_icon:)", "", y, flags=re.S)
    y = re.sub(r'diamond_color: ".*?"', 'diamond_color: "%s"' % color, y)
    y = re.sub(r"(description: \|\n).*?(?=    slura_min)", lambda m: m[1] + "      " + desc + "\n", y, count=1, flags=re.S)
    y = re.sub(r'\nwidgets: ".*?"\n', "\n", y)
    write(p / "Maraset.yaml", y)
    x = (MODEL / "RAbstractallowing.xml").read_text(encoding="utf-8-sig").replace("shicalculator", low)
    x = re.sub(r"\s*<SRID>SRID_(shidialer|shimessages)</SRID>", "", x)
    write(p / "RAbstractallowing.xml", x)
    for f in ("OEntry", "LAPrevent"):
        write(p / "base" / (f + ".mara"), (MODEL / "base" / (f + ".mara")).read_text(encoding="utf-8-sig").replace("ShiCalculator", app))
    code = (p / "base" / "TemplateView.mara").read_text(encoding="utf-8")
    used = [k for k in T if '"%s"' % k in code]
    for lang in LANGS:
        head = (MODEL / "langs" / (lang + ".slpl")).read_text(encoding="utf-8-sig").split("msgid")[0].strip()
        body = "\n\n".join('msgid "%s"\nmsgstr "%s"' % (k, k if lang == "en-US" else T[k][COL[lang]]) for k in used)
        write(p / "langs" / (lang + ".slpl"), head + "\n\n" + body + "\n")
    a = p / (app + ".slasset")
    a.mkdir(exist_ok=True)
    icon(app).save(a / (app + ".png"))
    if app == "ShiMahjong":
        for k in range(28):
            tile(k).save(a / ("t%d.png" % k))
    if app == "ShiTicTacToe":
        mark(True).save(a / "cross.png"); mark(False).save(a / "circle.png")
    print(app, len(used), "textes")
