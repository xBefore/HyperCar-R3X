"""Measured battery bounding volume, in mm; no assumed cable or tie geometry."""
from build123d import Align, Box

LENGTH_MM = 104.38
WIDTH_MM = 34.70
HEIGHT_MM = 20.93

def battery_envelope():
    return Box(LENGTH_MM, WIDTH_MM, HEIGHT_MM, align=(Align.MIN, Align.MIN, Align.MIN))
