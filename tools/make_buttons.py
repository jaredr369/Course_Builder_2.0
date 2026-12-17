from PIL import Image, ImageDraw, ImageFont
import sys
out = sys.argv[1]
W, H, S = 260, 64, 3            # display size, scale for sharpness
f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 22*S)
for label, name in [('Start Course','Start-Course'),('Syllabus','Syllabus'),('Student Resources','Student-Resources')]:
    im = Image.new('RGBA', (W*S, H*S), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,W*S-1,H*S-1], radius=8*S, fill=(80,0,0,255))
    d.text((W*S/2, H*S/2), label, font=f, fill=(255,255,255,255), anchor='mm')
    im.save(f'{out}/{name}.png')
print('ok')
