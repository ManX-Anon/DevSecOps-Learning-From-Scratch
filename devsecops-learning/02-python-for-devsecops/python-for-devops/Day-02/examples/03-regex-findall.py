import re

text = "The quick brown fox fox fox"
pattern = r"brown"
pattern2 = r"fox"
search = re.search(pattern, text)
match2 = re.findall(pattern2, text)
if match2:
    print("Found All:", match2)
else:
    print("Match for "+pattern2+" Not Found")
if search:
    print("Pattern found:", search.group())
else:
    print("Pattern not found")
