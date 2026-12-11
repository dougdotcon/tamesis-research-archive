from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import json, math, zipfile
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path('editorial/raster-cache/post-09')
OUT=Path('editorial/output/post-09'); OUT.mkdir(parents=True,exist_ok=True)
P=Path('/usr/share/fonts/truetype/inter')
def font(sz,bold=False):
    candidates=list(P.glob('*Bold*.otf' if bold else '*Regular*.otf'))+list(P.glob('*Bold*.ttf' if bold else '*Regular*.ttf'))
    if not candidates: candidates=[Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]
    return ImageFont.truetype(str(candidates[0]),sz)
INK='#22243A'; MUTED='#53566B'; PALE=['#F4F0FB','#F1F6F3','#FFF5E8','#EEF3FC']; ACC='#6661A8'; WHITE='#FFFFFF'
def text(d,xy,s,sz,bold=False,color=INK,width=900,spacing=12):
    f=font(sz,bold); x,y=xy
    for p in s.split('\n'):
        words=p.split(); line=''
        for w in words:
            t=(line+' '+w).strip()
            if d.textlength(t,font=f)>width and line:
                d.text((x,y),line,font=f,fill=color); y+=sz+spacing; line=w
            else: line=t
        if line: d.text((x,y),line,font=f,fill=color); y+=sz+spacing
        else: y+=sz//2
    return y
def roundimg(im,src,box):
    x,y,w,h=box
    p=ImageOps.fit(Image.open(src).convert('RGB'),(w,h),method=Image.Resampling.LANCZOS)
    mask=Image.new('L',(w,h)); ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=28,fill=255)
    im.paste(p,(x,y),mask)
def base(i,kicker):
    im=Image.new('RGB',(1080,1350),PALE[(i-1)%4]);d=ImageDraw.Draw(im)
    d.text((76,64),'TAMESIS RESEARCH  /  CIÊNCIA & TECNOLOGIA',font=font(23,True),fill=ACC)
    d.line((76,111,1004,111),fill='#C8C6D8',width=2)
    d.text((76,128),kicker.upper(),font=font(22,True),fill=MUTED)
    d.line((76,1250,1004,1250),fill='#C8C6D8',width=2)
    d.text((76,1273),'HOLONAUTA  /  PESQUISA E INFORMAÇÃO',font=font(21),fill=MUTED)
    d.text((920,1270),f'{i:02d}/12',font=font(24,True),fill=INK)
    return im,d
def card(d,x,y,w,h,heading,body,color=WHITE):
    d.rounded_rectangle((x,y,x+w,y+h),radius=25,fill=color)
    a=text(d,(x+28,y+24),heading,34,True,width=w-56)
    text(d,(x+28,a+8),body,29,color=MUTED,width=w-56,spacing=8)
def slide(i,kicker,title,body,extra=None):
    im,d=base(i,kicker); y=text(d,(76,182),title,65,True,width=928,spacing=9)
    y=text(d,(76,y+28),body,39,width=928,spacing=12)
    if extra: extra(im,d,max(y+28,570))
    im.save(OUT/f'{i:02d}.png')
def photo(i,kicker,title,body,asset,credit):
    im,d=base(i,kicker); y=text(d,(76,182),title,65,True,width=928,spacing=9)
    y=text(d,(76,y+24),body,37,width=928,spacing=11)
    p=ROOT/(asset+'.jpg')
    if p.exists():
        top=max(y+24,610); h=1165-top
        if h<230: raise ValueError('photo layout too small')
        roundimg(im,p,(76,top,928,h));d.text((76,1185),credit,font=font(20),fill=MUTED)
    else: raise FileNotFoundError(p)
    im.save(OUT/f'{i:02d}.png')
def boxes(items):
    def f(im,d,y):
        h=min(142,(1195-y-18*(len(items)-1))//len(items))
        for j,(a,b) in enumerate(items): card(d,76,y+j*(h+18),928,h,a,b)
    return f
im,d=base(1,'09 / inteligência artificial')
text(d,(76,182),'Como usamos IAs para fazer pesquisa científica?',78,True,width=928,spacing=7)
roundimg(im,ROOT/'server.jpg',(76,625,928,500))
d.text((76,1140),'Foto: CSIRO · CC BY 3.0 · recorte',font=font(20),fill=MUTED)
im.save(OUT/'01.png')
slide(2,'O problema','Uma resposta convincente pode estar errada.','Modelos de linguagem conseguem produzir textos plausíveis. Plausibilidade, porém, não é evidência.',boxes([('Hipótese','Uma afirmação que podemos investigar.'),('Evidência','Algo verificável que sustenta ou contraria a afirmação.')]))
slide(3,'O limite','Duas IAs concordaram. E daí?','Modelos podem compartilhar erros, vieses e fontes. A concordância não substitui uma verificação independente.',boxes([('Agente A','Propõe uma explicação.'),('Agente B','Precisa testar, não apenas concordar.')]))
slide(4,'Método','Uma IA propõe. Outra tenta refutar.','Separar papéis ajuda a procurar falhas antes de aceitar uma conclusão.',boxes([('Investigador','Formula a hipótese e busca evidências.'),('Crítico','Procura contraexemplos e inconsistências.'),('Revisor','Confere o resultado e registra limitações.')]))
def diagram(im,d,y):
    steps=['HIPÓTESE','INVESTIGADOR + CRÍTICO','EXPERIMENTO','RESULTADO AUDITADO']
    h=89
    for j,s in enumerate(steps):
        yy=y+j*132
        d.rounded_rectangle((140,yy,940,yy+h),radius=20,fill=WHITE)
        d.text((540,yy+44),s,font=font(31,True),fill=INK,anchor='mm')
        if j<3:
            d.line((540,yy+h,540,yy+h+29),fill=ACC,width=5)
            d.polygon([(528,yy+h+23),(552,yy+h+23),(540,yy+h+38)],fill=ACC)
slide(5,'Arquitetura','O fluxo de investigação','Um esquema conceitual de trabalho multiagente.',diagram)
slide(6,'Rastreabilidade','Antes do teste, registre a hipótese.','O que seria observado se ela fosse verdadeira? E o que faria você rejeitá-la?',boxes([('Previsão','O resultado esperado.'),('Modelo nulo','Uma explicação de referência.'),('Critério','O limiar definido antes da análise.')]))
photo(7,'Reprodução','Outra pessoa consegue reproduzir?','Código, parâmetros, versões e dados precisam ser documentados para que o teste possa ser repetido.','workstation','Foto: Wikideas1 · CC0 1.0 · recorte')
def chart(im,d,y):
    vals=[n*n+n+41 for n in range(41)]
    prime=lambda k: k>1 and all(k%j for j in range(2,math.isqrt(k)+1))
    colors=['#7771B5' if prime(v) else '#D56F72' for v in vals]
    fig,ax=plt.subplots(figsize=(8.9,4.3),dpi=110);fig.patch.set_facecolor('white');ax.scatter(range(41),vals,c=colors,s=38)
    ax.annotate('40 → 1681 = 41²',(40,1681),xytext=(16,1500),arrowprops=dict(arrowstyle='->',color='#D56F72'),fontsize=12)
    ax.set_xlabel('n');ax.set_ylabel('n² + n + 41');ax.spines[['top','right']].set_visible(False);ax.grid(alpha=.16);fig.tight_layout()
    p=OUT/'counterexample-chart.png';fig.savefig(p);plt.close(fig)
    roundimg(im,p,(76,y,928,min(470,1180-y)));p.unlink()
slide(8,'Exemplo didático','40 acertos não provam uma regra.','A expressão n² + n + 41 gera primos de n = 0 a 39. Mas n = 40 produz 1681, que não é primo.',chart)
slide(9,'Discovery Engine','Na Tamesis, o método vira software.','O repositório descreve módulos que estruturam hipóteses, enumeram casos e buscam candidatos a demonstrações.',boxes([('Hypothesis Engine','Transforma uma afirmação em especificação testável.'),('Mathematical Discovery Engine','Enumeração, álgebra simbólica e simulação.')]))
slide(10,'Refutação','Encontrar um erro é um resultado.','No exemplo anterior, basta um contraexemplo para derrubar a afirmação universal. O teste precisa procurar onde a hipótese falha.',boxes([('Não ocultar falhas','Registrar resultados negativos.'),('Não mudar a regra','Evitar ajustar o critério depois do teste.')]))
slide(11,'Limites','Testes não são uma prova matemática.','Uma simulação pode sugerir um padrão. Uma demonstração exige uma justificativa rigorosa; uma hipótese física exige evidência empírica.',boxes([('Simulação','Explora o comportamento de um modelo.'),('Validação','Exige critérios, evidências e revisão independente.')]))
slide(12,'Conclusão','A IA é um instrumento. A evidência é o critério.','A ciência não avança porque um sistema responde com confiança. Avança quando nossas hipóteses sobrevivem a tentativas sérias de refutação.',boxes([('E você?','Confiaria em uma descoberta feita por IA sem reproduzir o resultado?')]))
caption="""Na Tamesis, não utilizamos inteligência artificial apenas para responder perguntas. Exploramos arquiteturas em que diferentes agentes investigam hipóteses, procuram inconsistências e ajudam a reproduzir resultados.

Uma das partes mais importantes desse processo é descobrir onde estamos errados. Uma hipótese que não sobrevive aos testes também produz conhecimento.

A inteligência artificial pode acelerar a investigação, mas não substitui evidências, demonstrações matemáticas ou validação independente.

Música: Derezzed — Daft Punk
"""
(OUT/'legenda.txt').write_text(caption)
(OUT/'creditos.txt').write_text('Fotos recortadas e reencodadas: CSIRO, CC BY 3.0 https://creativecommons.org/licenses/by/3.0/ ; Wikideas1, CC0 1.0 https://creativecommons.org/publicdomain/zero/1.0/ .\nFontes: https://arxiv.org/abs/2210.03629 ; https://arxiv.org/abs/2303.11366 ; https://github.com/dougdotcon/tamesis-research-archive/tree/main/06_DISCOVERY_ENGINE . Exemplo matemático didático, não resultado interno.\n'+(ROOT/'provenance.json').read_text())
imgs=sorted(OUT.glob('[0-9][0-9].png'));assert len(imgs)==12
preview=Image.new('RGB',(1080,1350),'#e7e7e7')
for j,p in enumerate(imgs):
    with Image.open(p) as m:
        assert m.size==(1080,1350);preview.paste(m.resize((270,337)),((j%4)*270,(j//4)*337))
preview.save(OUT/'preview.jpg',quality=90)
with zipfile.ZipFile(OUT/'holonauta_post_09.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in imgs+[OUT/'legenda.txt',OUT/'creditos.txt',OUT/'preview.jpg']: z.write(p,p.name)
with zipfile.ZipFile(OUT/'holonauta_post_09.zip') as z: assert z.testzip() is None
