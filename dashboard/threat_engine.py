"""
Threat Analysis Engine
Maps detected objects to threat levels.
"""

THREAT_LEVELS = {
    "smoke": "WARNING",
    "knife": "MEDIUM",
    "gun": "HIGH",
    "heavy-weapon": "CRITICAL",
    "fire": "CRITICAL"
}


def get_threat(label):
    """
    Returns the threat level for a detected object.
    """
    return THREAT_LEVELS.get(label.lower(), "UNKNOWN")


def get_color(level):
    """
    Returns BGR color for OpenCV.
    """

    colors = {
        "WARNING": (0, 255, 255),      # Yellow
        "MEDIUM": (0, 165, 255),       # Orange
        "HIGH": (0, 0, 255),           # Red
        "CRITICAL": (0, 0, 180),       # Dark Red
        "UNKNOWN": (255, 255, 255)
    }

    return colors.get(level, (255, 255, 255))