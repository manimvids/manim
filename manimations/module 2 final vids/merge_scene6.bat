@echo off
REM Merge Scene 6 video with audio, audio starts at 0.0 seconds (no delay)
REM Hold last frame so the scene stays visible until narration ends

ffmpeg -y -i "scenes\Scene6_Module2Closing.mp4" -i "audio\M2- scene 6.mp3" ^
  -filter:v "tpad=stop_mode=clone:stop_duration=600" ^
  -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -shortest "Scene6_with_audio.mp4"

echo.
echo Scene 6 merged successfully!
echo Output: Scene6_with_audio.mp4
pause
