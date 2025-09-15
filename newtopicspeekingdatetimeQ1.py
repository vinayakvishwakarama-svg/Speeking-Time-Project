import pyttsx3
import datetime
engine=pyttsx3.init()
engine.say("hello how can i help you")
engine.runAndWait()
a=datetime.datetime.now()
print(a)
engine.say("todays date is "+str(a))
engine.runAndWait()

