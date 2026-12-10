"""Offline PDF renderer for this note; optional dependency: reportlab.
Run from any directory with python3 paper/build_pdf.py.
Fonts: DejaVu Serif/Sans from a standard Linux distribution.
main.tex is an alternate typesetting source for the same theorem and proof.
"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
here=Path(__file__).resolve().parent
for k,n in [('serif','DejaVuSerif'),('bold','DejaVuSerif-Bold'),('sans','DejaVuSans')]:
    pdfmetrics.registerFont(TTFont(k,str(Path('/usr/share/fonts/truetype/dejavu')/(n+'.ttf'))))
W,H=A4
margin=62
doc=canvas.Canvas(str(here/'main.pdf'),pagesize=A4, invariant=1)
doc.setTitle('A finite trap for mirror curves in random polyominoes')
doc.setAuthor('Prepared for Yusuke Saito with OpenAI Codex')
ink=HexColor('#1c2734'); blue=HexColor('#145782'); gray=HexColor('#617180')
def style(size=11,lead=16,center=False,font='serif',colour=ink):
    return ParagraphStyle('_',fontName=font,fontSize=size,leading=lead,textColor=colour,alignment=TA_CENTER if center else 0)
def p(s,size=11,lead=16,after=8,center=False,font='serif',colour=ink):
    global y
    para=Paragraph(s,style(size,lead,center,font,colour))
    w,h=para.wrap(W-2*margin,H)
    y-=h
    para.drawOn(doc,margin,y)
    y-=after
def footer(n):
    doc.setStrokeColor(HexColor('#cbd5db'));doc.line(margin,42,W-margin,42)
    doc.setFont('sans',8);doc.setFillColor(gray)
    doc.drawString(margin,28,'RESEARCH NOTE   /   10 DECEMBER 2026')
    doc.drawRightString(W-margin,28,str(n))
    assert y>47,(n,y)
    doc.showPage()
y=H-56
p('A finite trap for mirror curves<br/>in random polyominoes',22,27,9,True,'bold')
p('Prepared for Yusuke Saito with OpenAI Codex',11,15,2,True)
p('December 10, 2026',9,13,21,True,'sans',gray)
p('A four-cell local configuration traps a mirror-curve orbit. By the lattice-cluster pattern theorem, all but an exponentially small proportion of free polyominoes of area n have more than cn orbits for some constant c &gt; 0. In particular, the monolinear proportion in OEIS A397065 tends to zero.')
p('1.  The eight-site pattern',15,20,8,False,'bold')
p('A polyomino is a finite nonempty side-connected set of square lattice cells, possibly with holes. In each cell join successive side midpoints by four diagonal segments. At a shared side continue straight; at a boundary side reflect specularly. Crossings are not junctions. The resulting unoriented circuits partition the segments; write L(P) for their number.')
p('Label cells by their lower-left corners. Require the four sites B = {(0,0), (1,0), (0,1), (1,1)} to be occupied and V = {(-1,0), (0,-1), (2,1), (1,2)} to be vacant. All other sites are unrestricted. The following four reflection points form a closed orbit:')
p('(2, 3/2) → (3/2, 2) → (0, 1/2) → (1/2, 0) → (2, 3/2).',11,16,7,True)
p('The exterior cells at the right, top, left and bottom bounces are respectively (2,1), (1,2), (-1,0) and (0,-1). All are absent. The two longer legs cross only shared sides inside B. No leg meets a lattice vertex.')
scale=28; x0=W/2-scale; y0=y-3*scale
def xy(x,y): return x0+scale*x,y0+scale*y
doc.setStrokeColor(gray);doc.setLineWidth(.5)
for a,b in [(-1,0),(0,-1),(2,1),(1,2)]:
    doc.rect(*xy(a,b),scale,scale)
    doc.line(*xy(a+.4,b+.4),*xy(a+.6,b+.6))
    doc.line(*xy(a+.6,b+.4),*xy(a+.4,b+.6))
doc.setFillColor(HexColor('#e4eff4'))
for a,b in [(0,0),(0,1),(1,0),(1,1)]:
    doc.rect(*xy(a,b),scale,scale,fill=1)
vs=[(2,1.5),(1.5,2),(0,.5),(.5,0)]
doc.setStrokeColor(blue);doc.setFillColor(blue);doc.setLineWidth(2)
for i,z in enumerate(vs):
    doc.line(*xy(*z),*xy(*vs[(i+1)%4]));doc.circle(*xy(*z),1.8,fill=1,stroke=0)
y-=4*scale+6
p('The orbit within the four occupied cells. Crosses mark required vacancies.',9,12,0,True,'sans',gray)
footer(1)
y=H-55
p('2.  From a local orbit to a counting theorem',17,23,12,False,'bold')
p('Let T(P) count translates, not rotations, of the specified pattern. The orbit has bounding box exactly [0,2] × [0,2]; hence different translations give different unoriented orbits, even if pattern supports overlap. Thus L(P) ≥ T(P). The pattern is proper in Madras’s sense: adjoining a horizontal tail (2,0), (3,0), …, (m,0) gives arbitrarily large site animals without filling any of V.')
p('Theorem. There exist c &gt; 0 and 0 &lt; q &lt; 1 such that, for all sufficiently large n, at most a fraction 8q<super>n</super> of free n-cell polyominoes have L(P) ≤ cn.',11,17,10,False,'bold')
p('Proof. Let F<sub>n</sub> count square-lattice site animals up to translation. Their growth constant is λ = lim F<sub>n</sub><super>1/n</super>. For a fixed c, let H<sub>n</sub>(c) count such animals with at most cn translates of the pattern. With unit weights, Madras’s Theorem 2.1 and Proposition 3.1 give a c &gt; 0 with')
p('lim sup H<sub>n</sub>(c)<super>1/n</super> &lt; λ.',13,20,10,True)
p('Divide by F<sub>n</sub><super>1/n</super> and choose q strictly between the resulting upper limit and 1. Eventually H<sub>n</sub>(c)/F<sub>n</sub> ≤ q<super>n</super>. Each fixed representative with L(P) ≤ cn has T(P) ≤ cn. The loop condition is invariant under all eight square symmetries. Every free shape represents one to eight fixed shapes, so the exceptional free count is at most H<sub>n</sub>(c), and the total free count is at least F<sub>n</sub>/8. This proves the bound.')
p('Since 1 ≤ cn eventually, the monolinear proportion tends to zero exponentially. The proof does not imply monotonicity at each size, a specific decay rate, or an enumeration formula. Hemmer treats Young diagrams, a different ensemble.')
p('References',14,20,5,False,'bold')
p('1. William Montgomery, <link href="https://oeis.org/A397065" color="#145782">OEIS A397065</link> (2026), comment on the monolinear fraction.',9,14,4)
p('2. Neal Madras, <link href="https://arxiv.org/abs/math/9902161" color="#145782">A pattern theorem for lattice clusters</link> (1999), Theorem 2.1 and Proposition 3.1. arXiv:math/9902161.',9,14,4)
p('3. David Hemmer, <link href="https://arxiv.org/abs/2609.16533" color="#145782">Billiard Orbits in Young Diagrams: Medial Links, Bicycle Spaces, and Domino Tilings</link> (2026). arXiv:2609.16533.',9,14,11)
p('AI-assisted research note. Not peer-reviewed. Priority and independent human verification are not claimed.',9,13,0,False,'sans',gray)
footer(2)
doc.save()
