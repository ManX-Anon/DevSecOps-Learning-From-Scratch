import re

text = "The quick brown fox fox fox"
pattern = r"quick"

match = re.search(pattern, text) #Scans the entire string and returns the first match found.
match2 = re.findall("fox", text)
if match2:
    print("Match Found:", match2)
if match:
    print("Match found:", match.group()) 
else:
    print("No match")
