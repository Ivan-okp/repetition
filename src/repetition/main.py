from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn

from repetition.database_core.database import db_helper
from repetition.models.base_model import Base
from repetition.routers.item_router import router as router_for_items
from repetition.routers.user_router import router as router_for_users

@asynccontextmanager
async def lifespan(
        app: FastAPI
):
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router_for_items)
app.include_router(router_for_users)



if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)