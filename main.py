from fastapi import FastAPI

from routers.books import router as books_router
from routers.members import router as members_router
from routers.issues import router as issues_router
from routers.dashboard import router as dashboard_router

app = FastAPI(
    title="Library Management System"
)

app.include_router(books_router)
app.include_router(members_router)
app.include_router(issues_router)
app.include_router(dashboard_router)


@app.get("/")
def home():
    return {
        "message": "Library Management API Running"
    }