import pyttsx3
import PyPDF2
from tkinter.filedialog import *

book = askopenfilename()
pdfreader = PyPDF2.PdfReader(book)
page_no = len(pdfreader.pages)

for i in range(page_no):
    page = pdfreader.pages[i]
    text = page.extract_text()
    user = pyttsx3.init()
    user.say(text)
    user.runAndWait()
