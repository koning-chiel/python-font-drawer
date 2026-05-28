from PIL import Image, ImageDraw, ImageFont


img = Image.open("./image.png")
draw = ImageDraw.Draw(img) 

text1 = "Type something here"

font1 = ImageFont.truetype('./font.ttf', 280) # 280 is the font size

draw.text((0,0), text1, font=font1, fill='black')

img.show()