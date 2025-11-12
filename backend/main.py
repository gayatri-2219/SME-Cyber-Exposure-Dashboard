from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, score

app = FastAPI()

# ✅ Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"] for more security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(score.router, prefix="/score", tags=["Score"])

@app.get("/")
def home():
    return {"message": "Backend running successfully!"}

