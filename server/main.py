import os
from datetime import datetime as dt
from fastapi import FastAPI
from fastapi.security import HTTPBasic
from conver.routes import router_convert
from genfiles.routes import router_genfiles
import pathlib
from contextlib import asynccontextmanager
__version__ = '0.0.1'


@asynccontextmanager
async def lifespan(app: FastAPI):
    uploads_dir = pathlib.Path("uploads")
    if not uploads_dir.exists():
        os.makedirs(uploads_dir, exist_ok=True)
        print("Папка создана")
    yield

app = FastAPI(lifespan=lifespan)
security = HTTPBasic()
_start_time = dt.now()

app.include_router(router_convert)
app.include_router(router_genfiles)




@app.get('/')
async def index():
    return {'version': __version__, "start-time": _start_time}


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app="main:app", host="0.0.0.0", reload=True)