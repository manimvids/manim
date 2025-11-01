@echo off
REM Merge Module 3 Scene 1 video with audio, audio starts at 0.0 seconds (no delay)
REM Hold last frame so the scene stays visible until narration ends

ffmpeg -y -i "scenes\Scene1_TypesOfData.mp4" -i "..\module_3_measure\module 3- audio\M3- scene 1.mp3" ^
  -filter:v "tpad=stop_mode=clone:stop_duration=600" ^
  -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -shortest "Scene1_with_audio.mp4"

echo.
echo Scene 1 merged successfully!
echo Output: Scene1_with_audio.mp4
pause
