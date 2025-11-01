@echo off
REM Merge Scene 1 video with audio
REM Audio starts at 0.0 seconds (synchronized with video start)
REM 
REM Visual Timeline (for reference):
REM 0:03 - Title "Identifying Improvement Opportunities"
REM 0:07 - Subtitle "Where to Look for Process Improvements"
REM 0:09 - Key areas + magnifying glass
REM 0:12 - "Customer Complaints" bullet
REM 0:17 - "Process Bottlenecks" bullet
REM 0:21 - "Quality Defects" bullet
REM 0:25 - "High Costs" bullet
REM 0:29 - "Long Cycle Times" bullet

ffmpeg -y -i "scenes\Scene1_ImprovementOpportunities.mp4" -i "audio\M2- scene 1.mp3" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "Scene1_with_audio.mp4"

echo.
echo Scene 1 merged successfully!
echo Output: Scene1_with_audio.mp4
pause
