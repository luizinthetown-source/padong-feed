@echo off
cd /d "%~dp0"
echo [try py -3.12] > log.txt
py -3.12 tts_multi.py >> log.txt 2>&1 && goto done
echo [install edge-tts for default python] >> log.txt
python -m pip install --user edge-tts >> log.txt 2>&1
python tts_multi.py >> log.txt 2>&1
:done
type log.txt
pause
