from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle, Polygon

def drawHxgn(Pdrawing:Drawing, Ppoints:list[tuple], PfillColor:str, PstrokeColor:str)->None:
    """Function that draws a svg polygon"""
    try:
        Pdrawing.add(Polygon(points=Ppoints, fill=PfillColor, stroke=PstrokeColor))
    except ValueError:
        print ("Incorrect parameters")
    return None

def drawSqr(Pdrawing:Drawing, Pstart:tuple, Psides:tuple, PfillColor:str, PstrokeColor:str)->None:
    """Function that draws a square"""
    try:
        Pdrawing.add(Rect(insert=Pstart, size=Psides, fill=PfillColor, stroke=PstrokeColor))
    except ValueError:
        print ("Incorrect parameters")
    return None

def drawCrcl(Pdrawing:Drawing, Pcenter:tuple, Pradius:int, PfillColor:str, PstrokeColor:str)->None:
    """Function that draws a circle"""
    try:
        Pdrawing.add(Circle(center=Pcenter, r=Pradius, fill=PfillColor, stroke=PstrokeColor))
    except ValueError:
        print ("Incorrect parameter inputs try again.")
    return None

def saveSvg(Pdrawing:Drawing, Pfilename)->None:
    """Function to save the svg drawing"""
    Pdrawing.saveas(Pfilename)
    return None
