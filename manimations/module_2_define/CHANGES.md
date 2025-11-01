# Module 2 Updates - Font Sizes & Timing

## Changes Made

### Global Config Updates (config.py)
- **Title Font**: 56 → 44 (reduced by 21%)
- **Subtitle Font**: 40 → 32 (reduced by 20%)
- **Heading Font**: 36 → 30 (reduced by 17%)
- **Body Font**: 28 → 24 (reduced by 14%)
- **Small Font**: 24 → 20 (reduced by 17%)

### Timing Updates
- **Fade In Time**: 0.5s → 0.8s
- **Transform Time**: 0.8s → 1.0s
- **Pause Time**: 1.5s → 2.5s

## Scene-by-Scene Changes

### Scene 1: Improvement Opportunities
**Size Reductions:**
- Magnifying glass: 0.8 → 0.6 scale
- Icon font size: 32 → 28
- Reduced spacing between items

**Timing Increases:**
- Title wait: 1s → 1.5s after write
- Subtitle wait: 1s → 2s after fade
- Magnifying glass wait: 0.5s → 1.5s
- Areas title wait: 0.5s → 2s
- Each area item wait: 0.3s → 1.5s
- Final wait: 2s → 3s
- Pulse effect: Added 2s before starting, 0.5s between items

**New Duration**: ~35-40 seconds (was ~10s)

---

### Scene 2: Project Scope & Objectives
**Size Reductions:**
- Target circles: 1.2/0.8/0.4 → 0.9/0.6/0.3 radius
- Target position: UP*1.2 → UP*0.8
- X mark font: 28 → 24
- SMART letter font: 36 → 30
- Reduced spacing throughout

**Timing Increases:**
- Title wait: 0.5s → 2s
- Target wait: 0.5s → 2s
- Scope title wait: 0.3s → 2s
- Each problem wait: 0.2s → 1.5s
- Transition wait: Added 1s before, 1s after
- SMART title wait: 0.3s → 2s
- Each SMART item wait: 0.2s → 1.5s
- Final wait: 2s → 3s

**New Duration**: ~40-45 seconds (was ~8.5s)

---

### Scene 3: Project Charter
**Size Reductions:**
- Document: 2.5x3 → 2x2.5, scale 0.7 → 0.6
- Document lines: 0.8 → 0.6 width
- Component boxes: 5 → 4.5 width, 0.8 → 0.7 height
- Reduced spacing throughout

**Timing Increases:**
- Title wait: Added 1.5s after write
- Subtitle wait: 0.5s → 2s
- Document wait: 0.5s → 2s
- Components title wait: 0.3s → 2s
- Each component box wait: 0.2s → 1.5s
- Description wait: 0.5s → 2s
- Final wait: 1.5s → maintained

**New Duration**: ~35-40 seconds (was ~8s)

---

### Scene 4: Voice of Customer & CTQ
**Size Reductions:**
- Customer head: 0.4 → 0.35 radius
- Speech bubble: 2x1.2 → 1.6x1
- VoC text: 20 → 18 font
- Customer icon scale: 0.8 → 0.7
- CTQ box: 3.5x2.5 → 3x2.2
- CTQ items font: 24 → 22

**Timing Increases:**
- Title wait: Added 1.5s after write
- Subtitle wait: 0.5s → 2s
- Customer icon wait: 0.5s → 2s
- VoC text wait: 0.5s → 2s
- Arrow wait: 0.3s → 1.5s
- CTQ box wait: 0.5s → 2s
- Each CTQ item wait: 0.2s → 1.5s
- Example label wait: 0.3s → 2s
- VoC example wait: 0.3s → 2s
- Arrow wait: 0.3s → 1.5s
- Final wait: 2s → 3s

**New Duration**: ~45-50 seconds (was ~8.5s)

---

### Scene 5: SIPOC Diagram
**Size Reductions:**
- SIPOC boxes: 2x1.8 → 1.7x1.6
- Letter font: 48 → 38
- Question font: SMALL-4 → SMALL-6
- Overall scale: 0.75 → 0.7
- Box spacing: 0.3 → 0.25

**Timing Increases:**
- Title wait: Added 1.5s after write
- Subtitle wait: 0.5s → 2s
- Each SIPOC element wait: 0.2s → 1.5s
- After all boxes: 1s → 2s
- Arrows wait: 1s → 2s
- Process highlight: Added 1s before, 2s during, 2s after
- Benefits title wait: 0.3s → 2s
- Each benefit wait: 0.2s → 1.5s
- Final wait: 2s → maintained

**New Duration**: ~50-55 seconds (was ~11s)

---

### Scene 6: Module 2 Closing
**Size Reductions:**
- Checkmark: 120 → 90 font
- Reduced spacing throughout

**Timing Increases:**
- Title wait: 0.5s → 2s
- Checkmark wait: 0.5s → 2s
- Summary wait: 1s → 2s
- Each topic wait: 0.2s → 1s
- After topics: 1s → 2s
- Final wait: 2s → 3s

**New Duration**: ~25-30 seconds (was ~5.5s)

---

## Total Module Duration

**Before**: ~52 seconds (without pauses)
**After**: ~230-250 seconds (3.8-4.2 minutes)

This timing is perfect for voiceover narration with natural pauses for explanation.

## Visual Improvements

1. **Better Screen Fit**: All content now fits comfortably in the frame
2. **Readable Text**: Reduced font sizes are still very readable
3. **Professional Pacing**: Slower animations feel more polished
4. **Voiceover Ready**: Adequate time for narration and explanation
5. **Natural Flow**: Pauses allow viewers to absorb information

## Rendering

To render with new settings:
```bash
cd "c:\Users\victo\OneDrive\Desktop\uptop videos\manimations\module_2_define"
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene1_ImprovementOpportunities
```

Or render all scenes:
```bash
..\.venv\Scripts\python.exe render_module2.py
```
