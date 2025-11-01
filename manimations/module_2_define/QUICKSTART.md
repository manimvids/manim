# Quick Start Guide - Module 2: Define Phase

## 🚀 Render All Scenes (Recommended)

```bash
cd "c:\Users\victo\OneDrive\Desktop\uptop videos\manimations\module_2_define"
python render_module2.py
```

This will render all 6 scenes in sequence at 1080p60.

## 🎬 Render Individual Scenes

### Scene 1: Improvement Opportunities
```bash
manim -pqh module2_define_phase.py Scene1_ImprovementOpportunities
```

### Scene 2: Project Scope & Objectives
```bash
manim -pqh module2_define_phase.py Scene2_ProjectScope
```

### Scene 3: Project Charter
```bash
manim -pqh module2_define_phase.py Scene3_ProjectCharter
```

### Scene 4: Voice of Customer & CTQ
```bash
manim -pqh module2_define_phase.py Scene4_VoiceOfCustomer
```

### Scene 5: SIPOC Diagram
```bash
manim -pqh module2_define_phase.py Scene5_SIPOC
```

### Scene 6: Closing
```bash
manim -pqh module2_define_phase.py Scene6_Module2Closing
```

## 🧪 Test Rendering (Low Quality)

For quick testing, use low quality rendering:
```bash
manim -pql module2_define_phase.py Scene1_ImprovementOpportunities
```

## 📁 Output Location

Videos are saved to:
```
manimations/media/videos/module2_define_phase/1080p60/
```

## 🎨 Scene Overview

| Scene | Name | Duration | Key Features |
|-------|------|----------|--------------|
| 1 | Improvement Opportunities | ~10s | Magnifying glass, 5 key areas, pulse effects |
| 2 | Project Scope | ~8.5s | Target icon, SMART objectives |
| 3 | Project Charter | ~8s | Document icon, expandable components |
| 4 | Voice of Customer | ~8.5s | Customer icon, VoC→CTQ transformation |
| 5 | SIPOC Diagram | ~11s | 5 connected boxes, flow arrows |
| 6 | Closing | ~5.5s | Completion summary, next module teaser |

**Total Duration**: ~3-3.5 minutes

## ⚙️ Quality Settings

- **-pqh**: High quality (1080p60) - Final render
- **-pqm**: Medium quality (720p30) - Preview
- **-pql**: Low quality (480p15) - Quick test
- **-p**: Preview after rendering
- **-s**: Save last frame only (for thumbnails)

## 🎯 Interactive Features

Each scene includes:
- ✅ Smooth entrance animations
- ✅ Interactive element highlighting
- ✅ Sequential reveals
- ✅ Professional transitions
- ✅ Icon-based visualizations
- ✅ Color-coded emphasis

## 🎨 Design Consistency

All scenes follow Module 1 format:
- White background (#FFFFFF)
- Primary red (#C41E3A) for titles and emphasis
- Accent red (#E63946) for highlights
- Dark grey (#2B2D42) for body text
- Clean, modern typography
- Professional animations

## 🔧 Troubleshooting

### Import Error
If you get an import error for `config.py`:
```bash
# Make sure you're in the correct directory
cd "c:\Users\victo\OneDrive\Desktop\uptop videos\manimations\module_2_define"
```

### Slow Rendering
- Use `-pql` for testing
- Render scenes individually
- Close other applications

### Video Not Playing
- Check output folder
- Use VLC or similar player
- Verify rendering completed without errors

## 📝 Next Steps

1. **Render all scenes** using `render_module2.py`
2. **Review output** in media folder
3. **Add voiceovers** (see scene_notes.md for sync points)
4. **Concatenate videos** using ffmpeg or video editor
5. **Export final module** video

## 🎤 Voiceover Integration

Sync points are documented in `scene_notes.md`. Each scene has suggested voiceover timing for professional narration.

## 💡 Tips

- **Preview first**: Always test with `-pql` before final render
- **Batch render**: Use `render_module2.py` for efficiency
- **Check timing**: Ensure scenes flow smoothly together
- **Color check**: Verify contrast on different displays
- **Audio sync**: Use scene_notes.md for voiceover timing

---

**Ready to render?** Run `python render_module2.py` to get started! 🎬
