import os
from PIL import Image, ImageDraw

W, H = 1024, 1024
img = Image.new("RGB", (W, H), (255, 243, 214))
d = ImageDraw.Draw(img, "RGBA")

# floor
d.rectangle([0, 800, W, H], fill=(244, 214, 165))
d.line([0, 800, W, 800], fill=(214, 175, 120), width=6)
d.ellipse([90, 790, 940, 900], fill=(0, 0, 0, 28))

BLACK = (35, 35, 42)
PINK = (255, 170, 185)
GOLD = (255, 199, 44)
GOLD_DARK = (196, 138, 10)

# tail curled around feet
d.arc([120, 650, 620, 880], start=10, end=175, fill=BLACK, width=52)

# cat body (sitting upright, center-left)
d.ellipse([180, 430, 540, 850], fill=BLACK)
# haunches
d.ellipse([150, 650, 330, 850], fill=BLACK)
d.ellipse([390, 650, 570, 850], fill=BLACK)
# front legs / paws together
d.rounded_rectangle([305, 620, 365, 845], radius=28, fill=BLACK)
d.rounded_rectangle([365, 620, 425, 845], radius=28, fill=BLACK)
d.line([365, 700, 365, 835], fill=(90, 90, 100), width=5)
d.ellipse([295, 820, 365, 860], fill=BLACK)
d.ellipse([365, 820, 435, 860], fill=BLACK)

# ears
d.polygon([(215, 300), (245, 130), (345, 235)], fill=BLACK)
d.polygon([(385, 235), (485, 130), (515, 300)], fill=BLACK)
d.polygon([(245, 275), (260, 180), (320, 240)], fill=PINK)
d.polygon([(410, 240), (470, 180), (485, 275)], fill=PINK)

# head
d.ellipse([185, 210, 545, 550], fill=BLACK)

# closed innocent eyes (curves)
d.arc([255, 360, 330, 420], start=15, end=165, fill=(255, 255, 255), width=10)
d.arc([400, 360, 475, 420], start=15, end=165, fill=(255, 255, 255), width=10)

# nose + mouth
d.polygon([(350, 435), (380, 435), (365, 455)], fill=PINK)
d.arc([330, 445, 365, 480], start=0, end=110, fill=(255, 255, 255), width=6)
d.arc([365, 445, 400, 480], start=70, end=180, fill=(255, 255, 255), width=6)

# whiskers
for y, dy in [(430, -18), (455, 0), (480, 18)]:
    d.line([285, y, 165, y + dy], fill=(255, 255, 255), width=6)
    d.line([445, y, 565, y + dy], fill=(255, 255, 255), width=6)

# gold coin stuck on forehead
cx, cy, r = 365, 285, 58
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=GOLD_DARK, width=9)
d.ellipse([cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16], outline=GOLD_DARK, width=5)
d.line([cx - 28, cy - 30, cx - 8, cy - 8], fill=(255, 255, 255), width=10)

# innocent blush + paw toes (refinement)
d.ellipse([232, 445, 292, 480], fill=(255, 150, 165, 110))
d.ellipse([438, 445, 498, 480], fill=(255, 150, 165, 110))
for px in (330, 350, 385, 405):
    d.line([px, 838, px, 855], fill=(120, 120, 132), width=4)
# tail tip resting beside the front paws
d.ellipse([455, 795, 585, 860], fill=BLACK)
d.arc([455, 795, 585, 860], start=300, end=140, fill=(90, 90, 102), width=5)

# cracked pink piggy bank (right), split in two halves with a jagged gap
PIG = (255, 155, 175)
PIG_DARK = (225, 110, 140)
# curly tail on the left half
d.arc([585, 630, 665, 710], start=90, end=430, fill=PIG_DARK, width=10)
# legs under each half
d.rounded_rectangle([665, 815, 715, 870], radius=10, fill=PIG_DARK)
d.rounded_rectangle([845, 815, 895, 870], radius=10, fill=PIG_DARK)
# left half and right half (small gap between them = the crack)
d.pieslice([615, 555, 915, 855], start=90, end=270, fill=PIG, outline=PIG_DARK, width=6)
d.pieslice([648, 555, 948, 855], start=-90, end=90, fill=PIG, outline=PIG_DARK, width=6)
# jagged crack edges facing each other
d.line([(765, 558), (740, 625), (772, 690), (742, 760), (765, 852)], fill=(150, 70, 95), width=7)
d.line([(798, 558), (773, 625), (805, 690), (775, 760), (798, 852)], fill=(150, 70, 95), width=7)
# coin slot on top of the left half
d.line([685, 590, 745, 575], fill=(120, 60, 80), width=13)
# ear + eye + snout on the right half
d.polygon([(812, 592), (838, 522), (878, 590)], fill=PIG, outline=PIG_DARK, width=5)
d.polygon([(830, 580), (842, 548), (862, 580)], fill=(255, 195, 208))
d.ellipse([848, 632, 876, 660], fill=BLACK)
d.ellipse([878, 682, 962, 762], fill=(255, 195, 208), outline=PIG_DARK, width=6)
d.ellipse([902, 706, 918, 738], fill=PIG_DARK)
d.ellipse([930, 706, 946, 738], fill=PIG_DARK)
# pink shards on the floor
d.polygon([(600, 880), (645, 855), (655, 890)], fill=PIG, outline=PIG_DARK, width=4)
d.polygon([(920, 885), (960, 862), (968, 895)], fill=PIG, outline=PIG_DARK, width=4)

# spilled coins toward cat
coins = [(620, 845, 46), (555, 865, 40), (690, 870, 42), (500, 840, 34),
         (760, 850, 38), (585, 815, 32), (660, 820, 30), (455, 870, 30)]
for x, y, r in coins:
    d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=GOLD, outline=GOLD_DARK, width=5)
    d.ellipse([x - r + 12, y - r // 2 + 7, x + r - 12, y + r // 2 - 7], outline=GOLD_DARK, width=3)

out_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
if out_env:
    out = out_env if out_env.endswith(".png") else os.path.join(out_env, "entry.png")
else:
    out = "/output/entry.png"
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
img.save(out, "PNG")
print(out)
print(os.path.getsize(out))
