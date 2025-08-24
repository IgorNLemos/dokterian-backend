from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import doctor_router

app = FastAPI()

#CORS Settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(doctor_router.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Dokterian Backend!"}