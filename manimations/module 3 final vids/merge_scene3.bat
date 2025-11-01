@echo off
REM Merge Module 3 Scene 3 video with audio, audio starts at 0.0 seconds (no delay)
REM Hold last frame so the scene stays visible until narration ends

ffmpeg -y -i "scenes\Scene3_SamplingTechniques.mp4" -i "..\module_3_measure\module 3- audio\M3- scene 3.mp3" ^
  -filter:v "tpad=stop_mode=clone:stop_duration=600" ^
  -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -shortest "Scene3_with_audio.mp4"

echo.
echo Scene 3 merged successfully!
echo Output: Scene3_with_audio.mp4
pause
