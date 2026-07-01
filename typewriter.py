# ============================================================
# TYPEWRITER.PY
# The Xonium Chronicles
# Typewriter Effect Module
# ============================================================

import time

def typewriter_print(text):
    """
    Prints text with a typewriter effect, displaying one word every 0.1 seconds.
    
    Args:
        text (str): The text to print with typewriter effect
    """
    words = text.split()
    
    for word in words:
        print(word, end=" ", flush=True)
        time.sleep(0.1)
    
    print()  # New line at the end
