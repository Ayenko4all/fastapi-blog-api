from fastapi import FastAPI

from database import engine, Base
import models

from blog import router as blog_router
from auth import router as auth_router


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Register routers
app.include_router(blog_router)
app.include_router(auth_router)


# Home route
@app.get("/healthcheck")
def home():
    return {
        "message": "Blog API is started"
    }
