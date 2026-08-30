"""Chapter 10 — Symmetry
Textbook-derived quiz bank for the Class IV exam-prep webapp.

The source chapter contains several drawing activities. For web use, those are
converted into objective questions while preserving the same symmetry,
reflection, and perspective task being tested.
"""


def q(id, prompt, options, answer, explanation, topic, difficulty="medium", figure=None, source=None):
    return {
        "id": id, "prompt": prompt, "options": options, "answer": answer,
        "explanation": explanation, "topic": topic, "difficulty": difficulty,
        "figure": figure, "source": source,
    }


def svg(body, h=180):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" width="100%" height="{h}" style="background:#fff;border:1px solid #e5e7eb;border-radius:14px">{body}</svg>'''


def line(x1, y1, x2, y2, dashed=False, color="#334155", width=3):
    dash = ' stroke-dasharray="7,6"' if dashed else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dash}/>'


def polygon(points, stroke="#2563eb", width=4):
    pts = " ".join(f"{x},{y}" for x, y in points)
    return f'<polygon points="{pts}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>'


def shape(kind, axis=None):
    pts = {
        "square": [(105,35),(215,35),(215,145),(105,145)],
        "rectangle": [(60,52),(260,52),(260,128),(60,128)],
        "equilateral": [(160,18),(75,148),(245,148)],
        "isosceles": [(160,20),(88,148),(232,148)],
        "scalene": [(68,142),(195,28),(250,145)],
        "rhombus": [(160,18),(245,90),(160,162),(75,90)],
        "pentagon": [(160,18),(242,77),(210,157),(110,157),(78,77)],
        "hexagon": [(102,25),(218,25),(275,90),(218,155),(102,155),(45,90)],
        "star": [(160,14),(181,68),(240,68),(193,103),(211,160),(160,126),(109,160),(127,103),(80,68),(139,68)],
    }
    axes = {
        "vertical": line(160,8,160,172,True),
        "horizontal": line(20,90,300,90,True),
        "diag": line(70,170,250,10,True),
    }
    return svg(polygon(pts[kind]) + (axes.get(axis, "")))


def letter(c):
    return svg(f'<text x="160" y="132" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="122" font-weight="700" fill="#2563eb">{c}</text>')


def digit(c):
    return svg(f'<text x="160" y="132" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="122" font-weight="700" fill="#2563eb">{c}</text>')


def mirror_fig(kind="triangle", mirror="vertical"):
    if kind == "triangle":
        body = polygon([(65,140),(112,45),(142,140)], stroke="#2563eb")
    elif kind == "zigzag":
        body = line(48,55,105,55,color="#2563eb") + line(105,55,75,90,color="#2563eb") + line(75,90,125,128,color="#2563eb")
    elif kind == "circle":
        body = '<circle cx="100" cy="90" r="42" fill="none" stroke="#2563eb" stroke-width="4"/>'
    elif kind == "boat":
        body = polygon([(48,110),(120,70),(154,110)], stroke="#2563eb") + line(48,110,154,110,color="#2563eb")
    else:
        body = polygon([(60,45),(110,45),(125,80),(85,135),(50,100)], stroke="#2563eb")
    if mirror == "vertical": axis = line(160,10,160,170,True,color="#64748b")
    elif mirror == "horizontal": axis = line(15,90,305,90,True,color="#64748b")
    else: axis = line(55,165,265,15,True,color="#64748b")
    return svg(body + axis)


def perspective_buildings(correct=True):
    if correct:
        widths=[48,40,32,25]; heights=[100,82,65,50]; xs=[35,102,157,205]
    else:
        widths=[38,38,38,38]; heights=[78,78,78,78]; xs=[35,88,141,194]
    body=''
    for x,w,h in zip(xs,widths,heights):
        y=145-h
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e0f2fe" stroke="#2563eb" stroke-width="3"/>'
        for r in range(3):
            for c in range(2):
                body += f'<rect x="{x+8+c*(w/2-4):.1f}" y="{y+12+r*18:.1f}" width="7" height="9" fill="#64748b"/>'
    return svg(body)


def perspective_compare():
    left = perspective_buildings(True).replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" width="100%" height="180" style="background:#fff;border:1px solid #e5e7eb;border-radius:14px">','').replace('</svg>','')
    # Build a second, intentionally non-perspective row with equal-sized buildings.
    right = ''
    for x in [175,225,275]:
        y=55
        right += f'<rect x="{x}" y="{y}" width="32" height="85" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>'
        for r in range(3):
            for c in range(2):
                right += f'<rect x="{x+7+c*12}" y="{y+12+r*20}" width="6" height="9" fill="#92400e"/>'
    # Compact custom comparison drawing.
    body = '<text x="80" y="20" font-family="Arial" font-size="18" font-weight="700">A</text>'
    body += '<text x="240" y="20" font-family="Arial" font-size="18" font-weight="700">B</text>'
    for x,w,h in [(20,48,105),(76,38,85),(124,28,62)]:
        y=150-h
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e0f2fe" stroke="#2563eb" stroke-width="3"/>'
        for r in range(3):
            body += f'<rect x="{x+8}" y="{y+12+r*18}" width="7" height="9" fill="#64748b"/>'
    body += right
    return svg(body)


def rail_track(labels=True):
    body = line(30,150,285,30,color="#334155",width=5)+line(60,150,285,30,color="#334155",width=5)
    for t in [0.08,0.20,0.34,0.50,0.68,0.84]:
        x1=30+(285-30)*t; y1=150+(30-150)*t
        x2=60+(285-60)*t; y2=150+(30-150)*t
        body += line(x1,y1,x2,y2,color="#64748b",width=3)
    if labels:
        for c,x,y in [("E",45,156),("D",95,128),("C",145,101),("B",195,75),("A",245,48)]:
            body += f'<text x="{x}" y="{y}" font-family="Arial" font-size="18" font-weight="700" fill="#0f172a">{c}</text>'
    body += '<circle cx="285" cy="30" r="5" fill="#ef4444"/><text x="230" y="20" font-family="Arial" font-size="14" fill="#991b1b">vanishing point</text>'
    return svg(body)


QUESTIONS=[]

# Page 129–130: line symmetry examples and Exercise 10.1.
base=[
("S01","How many lines of symmetry does an equilateral triangle have?",["0","1","2","3"],3,"An equilateral triangle has three lines of symmetry.","shapes","medium",shape("equilateral"),"p129 examples"),
("S02","How many lines of symmetry does an isosceles triangle have?",["0","1","2","3"],1,"An isosceles triangle has one line of symmetry.","shapes","medium",shape("isosceles"),"p129 examples"),
("S03","How many lines of symmetry does a scalene triangle have?",["0","1","2","3"],0,"A scalene triangle has no line of symmetry.","shapes","medium",shape("scalene"),"p129 examples"),
("S04","How many lines of symmetry does a square have?",["1","2","3","4"],3,"A square has four lines of symmetry.","shapes","medium",shape("square"),"p128"),
("S05","How many lines of symmetry does a rectangle have?",["1","2","3","4"],1,"A rectangle has two lines of symmetry.","shapes","medium",shape("rectangle"),"p128"),
("S06","How many lines of symmetry does this rhombus have?",["0","1","2","4"],2,"This rhombus has two lines of symmetry, along its diagonals.","shapes","hard",shape("rhombus"),"Ex 10.1 Q4(c)"),
("S09","Is the dotted vertical line a line of symmetry?",["Yes","No"],0,"The two halves of the square match exactly.","shapes","medium",shape("square","vertical"),"Ex 10.1 Q2 adaptation"),
("S10","Is the dotted diagonal a line of symmetry?",["Yes","No"],0,"A diagonal of a square is also a line of symmetry.","shapes","hard",shape("square","diag"),"Ex 10.1 Q2(b)"),
("S11","Is the dotted horizontal line a line of symmetry?",["Yes","No"],1,"This horizontal line does not divide the isosceles triangle into matching mirror halves.","shapes","medium",shape("isosceles","horizontal"),"Ex 10.1 Q2 adaptation"),
("S12","Is the dotted vertical line a line of symmetry?",["Yes","No"],1,"A scalene triangle has no line of symmetry.","shapes","medium",shape("scalene","vertical"),"Ex 10.1 Q2 adaptation"),
]
QUESTIONS += [q(*x) for x in base]

concept=[
("C01","Which statement best describes a line of symmetry?",["It divides a figure into two matching mirror-image halves.","It divides every figure into two triangles.","It must always be horizontal.","It must always be vertical."],0,"A line of symmetry divides a figure into two matching mirror-image halves.","concept","medium",None,"p127 definition"),
("C02","Which method from the chapter can be used to test a proposed line of symmetry?",["Fold along the proposed line.","Measure one side only.","Count the corners only.","Change the colour of the figure."],0,"Folding lets us check whether the two halves exactly coincide.","concept","medium",None,"p127 folding activity"),
]
QUESTIONS += [q(*x) for x in concept]

# Exercise 10.1 Q5. Answers are based on the textbook-style block capitals.
letters=[("A",1),("B",1),("C",1),("D",1),("E",1),("F",0),("G",0),("H",2),("I",2),("J",0),("K",1),("L",0),("M",1),("N",0),("O",2),("P",0),("Q",0),("R",0),("S",0),("T",1),("U",1),("V",1),("W",1),("X",2),("Y",1),("Z",0)]
for i,(c,n) in enumerate(letters,1):
    opts=["0","1","2","4"]
    exp = f"In the textbook-style block lettering, capital {c} has {n} line(s) of symmetry." if n else f"In the textbook-style block lettering, capital {c} has no line of symmetry."
    QUESTIONS.append(q(f"L{i:02d}",f"How many lines of symmetry does the capital letter {c} have?",opts,opts.index(str(n)),exp,"letters","hard" if n==2 else "medium",letter(c),"Ex 10.1 Q5"))

# Exercise 10.1 Q7. The digit 1 is deliberately omitted because the answer depends strongly on the printed glyph;
# the other textbook-style digits provide unambiguous items.
digits=[("0",2),("2",0),("3",0),("4",0),("5",0),("6",0),("7",0),("8",2),("9",0)]
for i,(c,n) in enumerate(digits,1):
    opts=["0","1","2","4"]
    exp=f"In the textbook-style printed digit, {c} has {n} line(s) of symmetry." if n else f"In the textbook-style printed digit, {c} has no line of symmetry."
    QUESTIONS.append(q(f"N{i:02d}",f"How many lines of symmetry does the digit {c} have?",opts,opts.index(str(n)),exp,"numbers","hard" if n==2 else "medium",digit(c),"Ex 10.1 Q7"))

# Reflection and mirror image: page 131–132 drawing tasks converted into objective checks.
reflection=[
("R01","A mirror line in mirror reflection is also called a:",["line of symmetry","reflected image","corner line","parallel line"],0,"The mirror line is also called the line of symmetry.","reflection","medium",None,"Ex 10.2 Q1(i)"),
("R02","A point reflected across a mirror line is:",["at the same perpendicular distance from the line","always larger","always above the original","at a random distance"],0,"The object point and its image are at equal perpendicular distances from the mirror line.","reflection","hard",None,"p131 working rules"),
("R03","The triangle is shown to the left of a vertical mirror line. Where should its reflection be?",["On the left","On the right","Above the line","Below the line"],1,"Reflection across a vertical mirror line places the image on the opposite side at equal distance.","reflection","medium",mirror_fig("triangle","vertical"),"Ex 10.2 Q2 adaptation"),
("R04","The triangle is above a horizontal mirror line. Where should its reflection be?",["Above the line","Below the line","To the left","On the same side"],1,"Reflection across a horizontal mirror line places the image below it at equal distance.","reflection","medium",mirror_fig("triangle","horizontal"),"Ex 10.2 Q2 adaptation"),
("R05","When drawing the reflection of a shape, corresponding points should be:",["at equal perpendicular distances from the mirror line","joined randomly","made larger","moved to the nearest corner"],0,"Each reflected point is the same perpendicular distance from the mirror line as the original point.","reflection","hard",None,"p131 working rules"),
("R06","Which instrument does the chapter demonstrate for checking whether a proposed line is a line of symmetry?",["A mirror","A ruler only","A compass only","A protractor only"],0,"The chapter demonstrates using a mirror to test symmetry.","reflection","medium",None,"p129"),
("R07","If a point lies exactly on the mirror line, its reflected image is:",["the same point","twice as far away","on the opposite corner","larger"],0,"A point on the mirror line maps onto itself.","reflection","hard",None,"p131 working rules"),
("R08","A reflection is best described as:",["a mirror image across a line","a smaller copy","a stretched copy","a random rotation"],0,"Reflection preserves the figure while producing a mirror image across the line.","reflection","medium",None,"Ex 10.2"),
("R09","The zigzag is shown above a horizontal mirror line. Its reflection must be drawn:",["below the line, at equal distances","above the line, larger","to the left only","with the same orientation on the same side"],0,"Every point moves to the opposite side, keeping equal perpendicular distance from the mirror line.","reflection","hard",mirror_fig("zigzag","horizontal"),"Ex 10.2 Q2(ii) adaptation"),
("R10","The circle is shown to the left of a vertical mirror line. Its reflected image will be:",["a circle of the same size on the right","a larger circle on the right","a triangle on the right","a smaller circle on the left"],0,"Reflection preserves shape and size and places the image on the opposite side.","reflection","medium",mirror_fig("circle","vertical"),"Ex 10.2 Q2(iii) adaptation"),
("R11","A boat-like figure is reflected in a horizontal mirror line. Which feature remains unchanged?",["Its size and shape","Its side of the mirror line","Its vertical position","Its distance from the mirror line"],0,"A reflection preserves size and shape; the image moves to the opposite side.","reflection","hard",mirror_fig("boat","horizontal"),"Ex 10.2 Q2(v) adaptation"),
("R12","A figure is reflected across a slanting mirror line. What is always true?",["The mirror line is the perpendicular bisector between each point and its image.","The image is always above the original.","The image is always smaller.","Only vertical lines can be mirror lines."],0,"For each point and its image, the mirror line is their perpendicular bisector.","reflection","hard",mirror_fig("polygon","diagonal"),"Ex 10.2 Q2(vi) adaptation"),
]
QUESTIONS += [q(*x) for x in reflection]

# Perspective, vanishing point and horizon: pages 133–136.
perspective=[
("P01","As an object goes farther away, it appears to be:",["bigger","smaller","biggest","unchanged"],1,"In perspective, objects appear smaller as they go farther away.","perspective","medium",None,"Ex 10.3 Q1(i)"),
("P02","In a perspective drawing, parallel railway lines appear to:",["meet at a vanishing point","become circles","move apart forever","turn horizontal"],0,"Parallel lines can appear to converge at a vanishing point in a perspective drawing.","perspective","medium",rail_track(False),"p133"),
("P03","The vanishing point usually lies on the:",["horizon line","bottom edge only","nearest object","mirror line"],0,"The chapter notes that the vanishing point usually lies on the horizon line.","perspective","medium",None,"p134"),
("P04","Which of the two drawings is in perspective?",["Drawing A","Drawing B"],0,"Drawing A uses perspective because the buildings become smaller with distance.","perspective","hard",perspective_compare(),"Ex 10.3 Q2"),
("P05","Why does the back face of a cube in perspective appear smaller?",["It is farther from the viewer","It has fewer corners","It is reflected","It changes shape"],0,"Parts farther from the viewer appear smaller in perspective.","perspective","hard",None,"p133 example"),
("P06","The horizon in this chapter can be considered to be the viewer's:",["eye level","shoe level","hand level","mirror level"],0,"The horizon is explained in relation to the viewer's eye level.","perspective","medium",None,"p134"),
("P07","Which statement shows correct perspective?",["Objects farther away appear smaller.","All distant objects stay exactly the same size.","The back of a cube is larger than the front.","Parallel lines cannot appear to meet."],0,"Correct perspective makes distant objects appear smaller.","perspective","hard",None,"p135–136"),
("P08","On the rail track, which labelled point is nearest to the vanishing point?",["B","C","D","E"],0,"Point B is nearest to the vanishing point among the labelled points in the question.","perspective","hard",rail_track(True),"Ex 10.3 Q3"),
]
QUESTIONS += [q(*x) for x in perspective]

assert len({x["id"] for x in QUESTIONS}) == len(QUESTIONS)
assert len(QUESTIONS) >= 60
