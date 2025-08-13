from fastapi import FastAPI
from app.routers import user,post,auth,vote
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins=["https://www.google.com","https://www.youtube.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def req():
    return {"message":"hello world"}

# Line used to make table in our database
# we don't need this line if we are using alembic
# models.Base.metadata.create_all(bind=engine)
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
   



