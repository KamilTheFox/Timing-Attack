import time
from fastapi import FastAPI, Body
from pydantic import BaseModel

app = FastAPI()

# Секретный ключ, который нужно найти
SECRET_KEY = "PASS123"

class KeyModel(BaseModel):
    key: str

def insecure_compare(provided: str, secret: str) -> bool:
    if len(provided) != len(secret):
        return False

    # Этот вариант просто для большей наглядности, что это работает в меньших масштабах
    for i in range(len(secret)):
        if provided[i] == secret[i]:
            time.sleep(0.001)
        else:
            return False

    # Этот вартант тоже уязвим, но для него нужно больше статистики или меньше шума
    #if not provided == secret:
    #    return False
    return True

@app.post("/check")
async def check_key(payload: KeyModel):
    start_time = time.perf_counter()
    is_valid = insecure_compare(payload.key, SECRET_KEY)
    end_time = time.perf_counter()

    return {
        "result": "access_granted" if is_valid else "access_denied",
        "debug_time": end_time - start_time # для тестов
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)