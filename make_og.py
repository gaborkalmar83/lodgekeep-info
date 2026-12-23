from PIL import Image, ImageDraw, ImageFont
W,H=1200,630
im=Image.new("RGB",(W,H),"#111315"); d=ImageDraw.Draw(im)
def font(names,size):
    for n in names:
        try: return ImageFont.truetype(n,size)
        except OSError: pass
    return ImageFont.load_default()
mono=font(["consola.ttf","DejaVuSansMono-Bold.ttf"],96)
mono=font(["consola.ttf","DejaVuSansMono-Bold.ttf"],78)
sans=font(["segoeui.ttf","DejaVuSans.ttf"],38)
small=font(["consola.ttf","DejaVuSansMono.ttf"],28)
word="CUMULOCALUS"; x=90
for ch in word:
    d.text((x,170),ch,font=mono,fill="#E6E3DC"); x+=int(d.textlength(ch,font=mono))+22
d.line((90,320,1110,320),fill="#2C3034",width=2)
d.rectangle((90,316,230,324),fill="#D9A441")
d.text((90,360),"Your own AI. On your phone, on your server,",font=sans,fill="#E6E3DC")
d.text((90,410),"under your control.",font=sans,fill="#E6E3DC")
d.text((90,540),"Private AI chat  -  cumulocalus.kalmarium.com",font=small,fill="#A09C93")
im.save("og-image.jpg",quality=85,optimize=True)
