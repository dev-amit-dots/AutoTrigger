import re

command = "open google and search what is laravel"

match = re.search(r"search (.+)", command)
print(match.group(1))  # laravel    # it return what you want searchs

app = re.search(r"open (.+?)( and|$)", command)
print(app.group(1))                  # it return which application open
