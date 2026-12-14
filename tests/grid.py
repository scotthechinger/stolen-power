import sys
from PIL import Image
out=sys.argv[1]; fs=sys.argv[2:]
ims=[Image.open(f) for f in fs]; ims=[im.resize((300,int(im.height*300/im.width))) for im in ims]
W=Image.new('RGB',(300*len(ims),max(i.height for i in ims)),'white')
for k,im in enumerate(ims): W.paste(im,(k*300,0))
W.save(out)
