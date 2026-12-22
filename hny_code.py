import math
import random
from PIL import Image, ImageDraw, ImageFont

W = 400
H = 400
kol_kadrov = 80
frames = []

random.seed(42)

balls = []
colors = [(220, 40, 40), (255, 200, 30), (60, 160, 255), (240, 100, 220)]
yarusy = [(80, 200, 90), (140, 250, 105), (190, 300, 120)]

for yarus in yarusy:
    top_y = yarus[0]
    bot_y = yarus[1]
    half_w = yarus[2]
    for j in range(7):
        y = random.randint(top_y + 20, bot_y - 12)
        k = (y - top_y) / (bot_y - top_y)
        max_x = int(half_w * k * 0.8)
        x = 200 + random.randint(-max_x, max_x)
        c = random.choice(colors)
        balls.append((x, y, c))

sneg = []
for i in range(70):
    sx = random.uniform(0, W)
    sy = random.uniform(0, H)
    sp = (H / kol_kadrov) * random.choice([1, 2])
    sz = random.randint(2, 5)
    ph = random.uniform(0, math.pi * 2)
    sneg.append([sx, sy, sp, sz, ph])

font = ImageFont.load_default(size=22)

star = []
for i in range(10):
    ugol = math.radians(i * 36 - 90)
    if i % 2 == 0:
        r = 18
    else:
        r = 8
    star.append((200 + r * math.cos(ugol), 72 + r * math.sin(ugol)))

for step in range(kol_kadrov):
    img = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(img)

    for y in range(H):
        r = int(10 + (y / H) * 20)
        g = int(18 + (y / H) * 35)
        b = int(45 + (y / H) * 55)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    draw.ellipse([-60, 310, 460, 440], fill=(210, 225, 245))
    draw.ellipse([-30, 325, 430, 450], fill=(240, 248, 255))
    draw.ellipse([130, 322, 270, 342], fill=(185, 205, 230))

    draw.rectangle([186, 290, 214, 332], fill=(90, 50, 20))

    for yarus in yarusy:
        top_y = yarus[0]
        bot_y = yarus[1]
        half_w = yarus[2]
        draw.polygon([(200, top_y), (200 - half_w, bot_y), (200 + half_w, bot_y)], fill=(22, 135, 55))
        draw.polygon([(200, top_y), (200, bot_y), (200 + half_w, bot_y)], fill=(16, 110, 45))

    for i in range(len(balls)):
        ox = balls[i][0]
        oy = balls[i][1]
        color = balls[i][2]
        if (step // 10 + i) % 2 == 0:
            c_now = color
        else:
            c_now = (color[0] // 2, color[1] // 2, color[2] // 2)
        draw.ellipse([ox - 4, oy - 4, ox + 4, oy + 4], fill=c_now)

    if (step // 8) % 2 == 0:
        draw.ellipse([180, 52, 220, 92], fill=(80, 75, 40))
    draw.polygon(star, fill=(255, 215, 0))

    for f in sneg:
        dx = math.sin(step * 0.15 + f[4]) * 3
        draw.ellipse([f[0] + dx, f[1], f[0] + dx + f[3], f[1] + f[3]], fill=(255, 255, 255))
        f[1] = (f[1] + f[2]) % H

    text = "HAPPY NEW YEAR!"
    box = draw.textbbox((0, 0), text, font=font)
    tx = (W - (box[2] - box[0])) // 2

    draw.text((tx + 2, 357), text, fill=(180, 200, 225), font=font)
    draw.text((tx, 355), text, fill=(195, 30, 45), font=font)

    frames.append(img)

frames[0].save("hny2.gif", save_all=True, append_images=frames[1:], duration=50, loop=0)
print("Готово")
