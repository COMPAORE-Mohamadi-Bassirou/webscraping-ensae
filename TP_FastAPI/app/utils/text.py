# STEP 2 - utils: a small tool, usable in any project
def clean_text(text: str) -> str:
    """Remove the spaces at both ends and the double spaces inside.
    "  Une   si longue lettre " -> "Une si longue lettre"
    """
    # split() découpe sur les espaces, puis on recolle avec un seul
    return " ".join(text.split())
