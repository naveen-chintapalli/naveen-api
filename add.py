"""from fastapi import FastAPI

app = FastAPI()

@app.get("/add")
def add(a: int, b: int):
    return {"sum": a + b}"""

"""4. Check Even or Odd
Route: /check/{number}
Return whether the number is even or odd."""
"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/check/{number}")

def check_even_odd(number: int):
    if number % 2 == 0:
        return {"number": number, "type": "even"}
    else:
        return {"number": number, "type": "odd"}"""

#5 POST endpoint that takes a string in the body and returns the reversed string
"""from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    text:str
@app.post("/reverse")
def reverse_string(data:TextInput):
    reverse_text = data.text[::-1]
    return {"original":data.text, "reversed":reversed_text}
"""

#6 Palindrome Checker
#Route: /palindrome/{text}
#Return true/false depending on whether the given string is a palindrome.
"""from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/palindrome/{text}")
def is_palindrome(text: str):
    normalized = ''.join(char.lower() for char in text if char in text if char.isalnum())
    result = normalized == normalized[::-1]
    return JSONResponse(content={"palindrome": result})
"""

"""7 Get Age Category
Route: /age-category
Takes a JSON body with an age and returns "child", "teen", "adult", or "senior".
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AgeInput(BaseModel):
    age: int
def get_age_category(age: int)->str:
    if age < 13:
        return "child"
    elif age < 18:
        return "teen"
    elif age < 65:
        return "adult"
    else:
        return "senior"

    @app.post("/age-category")
    def age_category(data: AgeInput):
        category = get_age_category(data.age)
        return {"category": age_category}    
    

   #7 BMI Calculator
#Route: /bmi
#Accepts JSON body with height (in cm) and weight (in kg), returns BMI and health category.


    
    


























    


