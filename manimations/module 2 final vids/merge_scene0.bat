@echo off
REM Merge Scene 0 video with audio, audio starts at 0.0 seconds (no delay)

ffmpeg -y -i "scenes\Scene0_Module2Intro.mp4" -i "audio\M2- intro.mp3" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "Scene0_with_audio.mp4"

echo.
echo Scene 0 merged successfully!
echo Output: Scene0_with_audio.mp4
pause
