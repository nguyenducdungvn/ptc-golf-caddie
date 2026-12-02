# Tạo ảnh thử: card.jpg (bảng điểm giả 4000x3000), face.jpg (khuôn mặt giả), bad.heic (tệp hỏng)
from PIL import Image, ImageDraw, ImageFont
im=Image.new("RGB",(4000,3000),(235,230,220));d=ImageDraw.Draw(im)
try:f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",70)
except Exception:f=None
for r in range(6):
  for c in range(20):
    d.rectangle([300+c*170,800+r*200,470+c*170,1000+r*200],outline=(0,0,0),width=4);d.text((340+c*170,850+r*200),str((r*c)%6+3),fill=(20,20,120),font=f)
im.save("card.jpg",quality=92)
f2=Image.new("RGB",(3000,4000),(120,160,200));d=ImageDraw.Draw(f2);d.ellipse([1000,1200,2000,2400],fill=(230,190,160));f2.save("face.jpg",quality=90)
open("bad.heic","wb").write(b"\x00\x00\x00\x18ftypheic"+b"\x00"*5000)
