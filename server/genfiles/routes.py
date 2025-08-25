import os
import pathlib
import aiofiles
from fastapi.responses import FileResponse
from fastapi.background import BackgroundTasks
from docxtpl import DocxTemplate
from fastapi import APIRouter, UploadFile, File, HTTPException, status, Request
from starlette.responses import JSONResponse

from server.genfiles.model import ErrorException

router_genfiles = APIRouter(
    prefix="/api"
)
def PasteDateFile(filename: str,context: dict)-> None:
    try:
        doc = DocxTemplate(filename)
        doc.render(context)
        doc.save(filename)
    except ErrorException as e:
        print(e.msg)

@router_genfiles.delete("/delete")
async def delete_file(filename: str):
    if filename not in os.listdir(os.path.join(os.getcwd(), "uploads")):
        return JSONResponse(status_code=status.HTTP_200_OK,
                            content=f"Файл {filename} не найден!")
    os.remove(os.path.join(os.getcwd(), "uploads", filename))
    return JSONResponse(status_code=status.HTTP_200_OK,
                            content=f"Файл {filename} удален!")


@router_genfiles.post("/generation")
async def upload_file(filename: UploadFile = File("file_to_convert")):
    try:
        suf = pathlib.Path(filename.filename).suffix
        if suf in [".docx"]:
            file_path = os.path.join("uploads", filename.filename)
            async with aiofiles.open(file_path, "wb") as out_file:
                while content := await filename.read(1024):
                    await out_file.write(content)
            # PasteDateFile(file_path, context)
            return {"sdsa"}
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail="Не допустимое расширение!"
        )
    except ErrorException as e:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Ошибка: {e.msg}"
        )
