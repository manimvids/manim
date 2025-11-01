@echo off
REM Merge Scene 3 video with audio; freeze last frame so video lasts at least as long as audio
REM Video: scenes\Scene3_ProjectCharter.mp4
REM Audio: audio\M2- scene 3.mp3

ffmpeg -y -i "scenes\Scene3_ProjectCharter.mp4" -i "audio\M2- scene 3.mp3" ^
  -filter:v "tpad=stop_mode=clone:stop_duration=600" ^
  -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -shortest "Scene3_with_audio.mp4"

echo.
echo Scene 3 merged successfully!
echo Output: Scene3_with_audio.mp4
pause
