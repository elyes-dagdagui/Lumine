# default.py

from core.pixel.color4 import Color4

COLORS = {
    "red":Color4(1,0,0,1),
    "green":Color4(0,1,0,1),
    "blue":Color4(0,0,1,1),
    "gray":Color4(0.5,0.5,0.5,1),
    "black":Color4(0,0,0,1),
    "white":Color4(1,1,1,1),
    "ltblue":Color4(0.67,0.84,0.9,1),
    "ltred":Color4(0.9,0.4,0.1,1),
    "orange":Color4(0.6,0.85,0.05,1)
}

DIMS={
    "100x100": [100,100],
    "320x320": [320,320],
    "540x540": [540,540],
    "690x690": [690,690],
    "850x850": [850,850],
    "1000x1000": [1000,1000]
}

PERFORMANCE_LEVELS = {
    "level1": 1,
    "level2": 2,
    "level3": 3,
    "level4": 4,
}

SLOPE = {
    "very_low": 0.1,
    "low": 0.25,
    "mid": 0.5,
    "high": 0.75,
    "very_high": 0.9,
    "max": 1
}

DIRECTION = {
    "vertical": 0,
    "horizontal": 1,
    "diagonal": 2
}