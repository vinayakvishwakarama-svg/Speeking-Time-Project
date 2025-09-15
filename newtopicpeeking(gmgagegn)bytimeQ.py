import webbrowser
import pyttsx3
import datetime
x=datetime.datetime.now().hour
if x>=4 and x<=11:
            engine=pyttsx3.init()
            engine.say("goodmorning")
            engine.runAndWait()
if x>=12 and x<=16:
            engine = pyttsx3.init()
            engine.say("goodafternoon")
            engine.runAndWait()
if x>=17 and x<=19:
            engine = pyttsx3.init()
            engine.say("goodevening")
            engine.runAndWait()
if x>=20 and x<=24:
            engine = pyttsx3.init()
            engine.say("goodnight")
            engine.runAndWait()



engine=pyttsx3.init()
engine.say("enter your name")
engine.runAndWait()
x=input("enter your name")
engine.say("enter your password")
engine.runAndWait()
y=input("enter your password")

if x=="seed" and y=="it":
    print("valid user")
    engine.say("valid user")
    engine.runAndWait()
    engine.say("how can i help you")
    engine.runAndWait()
    p = input("how can i help you")
    if p == "google":
        engine.say("open google")
        webbrowser.open("https://www.google.com")
        engine.runAndWait()
    if p == "youtube":
        engine.say("open youtube")
        webbrowser.open("https://www.youtube.com")
        engine.runAndWait()

else:
    print("invalid user")
    engine.say("invalid user")
    engine.runAndWait()









# import datetime
# x=datetime.datetime.now().hour
# if x>=6 and x<=11:
#     print("Goodmoring")
# elif x>=12 and x<=16:
#     print("Goodafternoon")
# else x>=17 and x<=19:
#     print("Good ")
