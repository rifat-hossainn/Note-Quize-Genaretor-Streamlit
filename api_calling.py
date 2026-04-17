from google import genai
from dotenv import load_dotenv
import os




##load api from env


load_dotenv()

api=os.getenv("API")


#create clint 

clint=genai.Client(api_key=api)

promt="""sumarize the picture in the note formate max 100 word,
and sure to add at markdown the nesasary word """

def notegenarator(images):
    response=clint.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,promt]
    )

    return response.text



def quizegenarator(images,dificulty):
    quizepromt=f"analysed the picture, Create or make some quize quistion based on {dificulty} and aslo so answer"
    response=clint.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,promt]
    )

    return response.text