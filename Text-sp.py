#test to speech
#pip install gTTS
from gtts import gTTS
def text_to_speech(text, lang="en"):
    speech=gTTS(text=text, lang=lang, slow=False)
    speech.save("output.mp3")
#pip install googletrans
from googletrans import Translator

def English_text_to_telugu(text):
    translator=Translator()
    translation=translator.translate(text, src='en', dest='te')
    telugu_text = translation.text
    print("telugu text:", telugu_text)
    speech=gTTS(text=telugu_text, lang='te', slow=False)
    speech.save("telugu_output.mp3")
    
text=input("Enter the text to convert to speech: ")
text_to_speech(text)
English_text_to_telugu(text)