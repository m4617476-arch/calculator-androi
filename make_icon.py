from PIL import Image, ImageDraw

S = 512
img = Image.new("RGBA", (S, S), (30, 31, 34, 255))
d = ImageDraw.Draw(img)

# بدنهٔ ماشین‌حساب
d.rounded_rectangle((56, 40, 456, 472), radius=60, fill=(43, 45, 49, 255))

# صفحهٔ نمایش
d.rounded_rectangle((104, 88, 408, 208), radius=28, fill=(17, 18, 20, 255))

# دکمه‌ها: ۳ ستون × ۳ ردیف
bw, bh = 96, 62
xs = [88, 208, 328]
ys = [240, 320, 400]

for r, y in enumerate(ys):
    for c, x in enumerate(xs):
        if r == 2:
            color = (76, 141, 255, 255) if c == 2 else (74, 77, 83, 255)
        else:
            color = (74, 77, 83, 255)
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=18, fill=color)

img.save("icon.png")
print("saved icon.png", img.size)
