import pathlib
import tempfile
import textract

from fastapi import APIRouter, UploadFile, File, HTTPException, status
import os
from datetime import datetime as dt
from server.conver.model import ConvertResult

router_convert = APIRouter(

)

@router_convert.post('/convert', response_model=ConvertResult)
async def convert_file(encoding: str = 'utf-8',
                       file: UploadFile = File("file_to_convert")):

    file_extension = pathlib.Path(file.filename).suffix
    if file_extension in ['.zip', '.7z']:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Недопустимый формат")
    _text = ""
    _result, _warning_message, _convert_start_time = "success", "", dt.now()


    with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as _file:
        _content = await file.read()
        _file.write(_content)
        _tmp_file_name = _file.name
    try:
        _text = textract.process(_tmp_file_name).decode(encoding)
    except Exception as e:
        _warning_message += f"Conversion issue: {str(e)}\n"
        _result = "warning"
        if "Rich Text" in str(e):
            os.rename(_tmp_file_name, _tmp_file_name + '.rtf')
            _tmp_file_name = _tmp_file_name + '.rtf'
        else:
            _result = "error"

    os.remove(_tmp_file_name)

    return {'result': _result,
            'text': _text,
            'file_name': file.filename,
            'messages': _warning_message}



