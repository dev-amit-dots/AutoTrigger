import webbrowser
from urllib.parse import quote
import os
import subprocess

data=input('Enter Application Name (Like: google,youtube...etc) : ')
#for youtube : https://www.youtube.com/results?search_query=laravel
#for google : https://google.com/search?q=laravel
match data:
    case 'youtube':
        query = quote(input('Enter what you want to search: '))
        url = f"https://www.youtube.com/results?search_query={query}"
        webbrowser.open(url)

    case 'google':
        query = quote(input('Enter what you want to search: '))
        url = f"https://www.google.com/search?q={query}"
        webbrowser.open(url)

    case 'chatgpt':
        # ChatGPT does not support direct URL search
        print("Opening ChatGPT (manual search required)")
        webbrowser.open("https://chat.openai.com/")

    case 'bing':
        query = quote(input('Enter what you want to search: '))
        url = f"https://www.bing.com/search?q={query}"
        webbrowser.open(url)

    case 'github':
        query = quote(input('Enter repository or topic: '))
        url = f"https://github.com/search?q={query}"
        webbrowser.open(url)

    case 'stackoverflow':
        query = quote(input('Enter your coding question: '))
        url = f"https://stackoverflow.com/search?q={query}"
        webbrowser.open(url)

    case 'wikipedia':
        query = quote(input('Enter topic name: '))
        url = f"https://en.wikipedia.org/wiki/{query}"
        webbrowser.open(url)

    case 'gmail':
        webbrowser.open("https://mail.google.com/")

    case 'drive':
        webbrowser.open("https://drive.google.com/")

    case 'maps':
        query = quote(input('Enter location: '))
        url = f"https://www.google.com/maps/search/{query}"
        webbrowser.open(url)
    case 'vscode':
        subprocess.Popen([
            r"C:\Users\Admin\AppData\Local\Programs\Microsoft VS Code\Code.exe"
        ])
    case 'notepad':
        os.system('notepad')
        print('Notepad Opened Successfully ')
    case 'notepad++':
    
        subprocess.Popen([
            r"C:\Program Files\Notepad++\notepad++.exe"
        ])
        print('Notepad++ Opened Successfully ')
    case 'calc':
        os.system('calc')
        print('Calculator Opened Successfully ')
    case 'xampp':
        subprocess.Popen([
            r"C:\xampp\xampp-control.exe"
        ])
        print('XAMPP Control Panel Opened Successfully ')
    case 'team':
        os.startfile(r"C:\Users\Admin\Desktop\Microsoft Teams.lnk")
        print('Microsoft Teams Opened Successfully ')
    case _:
        print('Application Not Found ❌')