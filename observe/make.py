import fitz,io,os,re
from fontTools import subset
from fontTools.ttLib import TTFont
ink=(.045,.13,.225); sea=(0,.4,.4); pale=(.9,.96,.95); gray=(.26,.35,.44);light=(.95,.965,.98);gold=(.99,.66,.22);white=(1,1,1)
src=open('manuscript.txt').read()
for lang in ['JA','EN']:
 ja=lang=='JA'
 def tr(s):return s.split('|')[-int(not ja)]
 d=fitz.open()
 F=[]
 for w in ('Regular','Bold'):
  if not ja:f=fitz.Font(fontfile='/usr/share/fonts/truetype/liberation/LiberationSans-'+w+'.ttf')
  else:
   ft=TTFont('/usr/share/fonts/opentype/noto/NotoSansCJK-'+w+'.ttc',fontNumber=0)
   opts=subset.Options();opts.retain_gids=True
   sub=subset.Subsetter(options=opts);sub.populate(text=src+open('make.py').read()+''.join(chr(i) for i in range(32,127)));sub.subset(ft)
   buf=io.BytesIO();ft.save(buf);f=fitz.Font(fontbuffer=buf.getvalue())
  F.append(f)
 def box(x,y,w,h,c):p.draw_rect((x,y,x+w,y+h),color=None,fill=c)
 def txt(x,y,s,z=11,b=0,c=ink,m=505):
  f=F[b];z=min(z,z*m/max(1,f.text_length(s,fontsize=z)))
  wr=fitz.TextWriter(p.rect);wr.append((x,y),s,font=f,fontsize=z);wr.write_text(p,color=c)
 def lines(s,z,width):
  line=''
  for word in (re.findall(r'[a-zA-Z0-9.,]+|.',s) if ja and not s.startswith('[') else s.split(' ')):
   test=line+(' ' if line and (not ja or s.startswith('[')) else '')+word
   if F[0].text_length(test,fontsize=z)>width and word not in '。、）':
    yield line;line=word
   else:line=test
  yield line
 def figure(k,y):
  import math as m
  h={'cover':147,'pendulum':131,'grid':143,'intervals':158,'costs':120}[k]
  box(45,y,505,h,ink)
  mint=(.31,.89,.79);slate=(.21,.35,.45)
  def line(x1,y1,x2,y2,c=white,w=1):p.draw_line((x1,y+y1),(x2,y+y2),width=w,color=c)
  def dot(x,u,r,c):p.draw_circle((x,y+u),r,color=None,fill=c)
  if k in ['cover','pendulum']:
   for j,rad in enumerate([30,60,120]):
    x=93+150*j;u=15
    if k=='cover':
     rad=[37,70,125][j]
    for q in range(23):
     a=-.65+q*.058
     dot(x+rad*m.sin(a),u+rad*m.cos(a),.9,slate)
    line(x,u,x,u+rad,slate)
    line(x,u,x+rad*.6,u+rad*.8,mint,1.7)
    line(x-10,u,x+10,u,white,2.5)
    dot(x+rad*.6,u+rad*.8,6,gold)
    txt(x-21,y+h-11,['A     0.5 m','B     1.0 m','C     2.0 m'][j],10,1,white)
  if k=='grid':
   for j in range(3):
    x=105+160*j
    for a in range(9):
     b=[int(a==8),a//3,a%3][j]
     dot(x+a%3*22,26+(a//3)*23,8,[mint,gold,(.57,.65,.98)][b])
    txt(x-13,y+101,['A    8 + 1','B    3 + 3 + 3','C    3 + 3 + 3'][j],11,1,white)
    txt(x-13,y+122,'G = '+str([1,6,6][j]),10,1,gold)
  if k=='intervals':
   for j,(lab,values,e) in enumerate([('x   cm',[30,60,120],3),('h   cm',[10,20,40],6)]):
    a=27+67*j;sc=3 if not j else 8
    txt(60,y+a+17,lab,11,1,white)
    line(112,a+10,522,a+10,slate)
    for idx,v in enumerate(values):
     x=115+sc*v;dy=a+idx*11
     line(x-e*sc,dy,x+e*sc,dy,[mint,gold,white][idx],6)
     dot(x,dy,2,ink);txt(x-4,y+dy-7,'ABC'[idx],9,1,white)
    pos=115+sc*[61,15][j]
    line(pos,a-6,pos,a+32,gold,1)
    txt(pos+9,y+a+43,['61  →  B','15  →  A + B'][j],10,1,gold)
  if k=='costs':
   for j,(label,v) in enumerate([('Δ',6.995875),('Q',3.246),('R',3.259125)]):
    yy=19+j*32;txt(62,y+yy+12,label,12,1,white)
    box(91,y+yy,365,15,slate);box(91,y+yy,365*v/8,15,[white,mint,gold][j])
    txt(470,y+yy+12,'%.4f'%v,11,1,white)
  return y+h+15
 toc=[]
 for n,part in enumerate(src.strip().split('@')[1:],1):
  a,title,*items=part.strip().splitlines();a="%02d   /   "%n+a;title=tr(title);toc.append([1,title,n])
  p=d.new_page(width=595,height=842)
  box(0,0,595,6,sea);txt(45,41,'T R I A    /    O B S E R V E    5 D',10,1,sea);txt(383,41,a,9,1,gray,167)
  txt(45,94,title,34 if n==1 else 24,1)
  box(45,113,505,1,pale);y=131
  for j,it in enumerate(items):
   k=it[0];s=tr(it[1:] if k in '#~!>%' else it)
   if k=='%':y=figure(s,y)
   elif k=='#':txt(45,y+16,s,15,1,sea);y+=32
   elif k=='!':box(45,y,505,36,pale);txt(57,y+23,s,12,1,sea,481);y+=49
   elif k=='>':
    cells=s.split(';');head=not items[j-1].startswith('>');w=505/len(cells)
    box(45,y,505,25,sea if head else light if j%2 else pale)
    for i,v in enumerate(cells):txt(54+i*w,y+17,v,10,head,white if head else ink,w-16)
    y+=25+(14 if not items[j+1].startswith('>') else 0)
   elif k=='~':
    box(45,720,505,62,light);box(45,720,3,62,sea)
    for i,l in enumerate(lines(s,10,476)):txt(58,741+15*i,l,10,0,gray,478)
   else:
    z=(12.8 if ja else 13) if n not in [1,2,13,20,24] else (12 if ja else 12.2)
    for l in lines(s,z,504):txt(45,y+13,l,z);y+=21 if ja else 19
    y+=13
  print(lang,n,y)
  txt(45,811,'DAI-TRIA     /     PREPRINT     1.2                                      OBSERVE   5D      •      2027-01-01',8,1,gray)
  txt(505,811,'%02d / 24'%n,9,1,sea)
 d.set_toc(toc)
 d.set_metadata({'author':'DAI-TRIA','title':'TRIA 5D Observe v1.2 — '+tr(src.splitlines()[2])})
 d.save('TRIA-5D-Observe-v1.2-'+lang+'.pdf',garbage=4,deflate=True)
