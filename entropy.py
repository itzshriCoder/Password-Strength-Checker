import math
import re

def calculate_entropy(password):
    if not password:
        return 0.0

    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26

    if re.search(r"[A-Z]", password):
        charset += 26

    if re.search(r"\d", password):
        charset += 10

    if re.search(r"[^a-zA-Z0-9]", password):
        charset += 32

    if charset == 0:
        return 0.0

    entropy = len(password) * math.log2(charset)

    return round(entropy, 2)