import re

text = "The quick brown fox jumps over the lazy brown dog"
pattern = r"brown"

replacement = "red"
pattern2 = "quick"
replacement2 = "fast"
new_text = re.sub(pattern, replacement, text)
new_text2 = re.sub(pattern2, replacement2, text)
print("First Modification:", new_text)
print("Second Modification:", new_text2)
