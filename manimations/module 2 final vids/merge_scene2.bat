@echo off
REM Merge Scene 2 video with audio, audio starts at 0.0 seconds (no delay)

ffmpeg -y -i "scenes\Scene2_ProjectScope.mp4" -i "audio\M2- scene 2.mp3" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "Scene2_with_audio.mp4"

echo.
echo Scene 2 merged successfully!
echo Output: Scene2_with_audio.mp4
pause
