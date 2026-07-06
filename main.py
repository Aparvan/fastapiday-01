from fastapi import FastAPI

app = FastAPI()

#/->endpoint
#/students->endpoint
#/books->endpoint


@app.get('/student')
def greet():
    return {
        "Message":"Good afternoon"
    }

@app.get('/students')
def get_student():
    return{
        "name":"RAJA BALLA",
        "city":"PURSHOTAMPUR"
    }