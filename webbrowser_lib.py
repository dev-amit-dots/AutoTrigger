import webbrowser  #this lib open any urls

# webbrowser.open("https://google.com")

query = input('Enter Question : ')
url = f"https://www.google.com/search?q={query}"
webbrowser.open(url)
