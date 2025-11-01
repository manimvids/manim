# Module 2: Define Phase - UPDATED VERSION ✅

## ✨ What's Been Fixed

### 1. **Font Sizes Reduced** (Content fits better on screen)
- Title: 56 → **44** (-21%)
- Subtitle: 40 → **32** (-20%)
- Heading: 36 → **30** (-17%)
- Body: 28 → **24** (-14%)
- Small: 24 → **20** (-17%)

### 2. **Timing Extended** (Perfect for voiceover)
- All animations slowed down by 50-100%
- Added 1.5-2 second pauses after each element
- Total duration increased from ~52s to **~4 minutes**

### 3. **Visual Elements Scaled Down**
- Icons and graphics reduced by 15-30%
- Better spacing and positioning
- Content centered and balanced

---

## 📊 New Scene Durations

| Scene | Old Duration | New Duration | Increase |
|-------|-------------|--------------|----------|
| Scene 1: Improvement Opportunities | ~10s | **35-40s** | +300% |
| Scene 2: Project Scope | ~8.5s | **40-45s** | +400% |
| Scene 3: Project Charter | ~8s | **35-40s** | +400% |
| Scene 4: Voice of Customer | ~8.5s | **45-50s** | +500% |
| Scene 5: SIPOC Diagram | ~11s | **50-55s** | +400% |
| Scene 6: Closing | ~5.5s | **25-30s** | +450% |
| **TOTAL** | **~52s** | **~230-250s** | **~4 minutes** |

---

## 🎬 Rendering Instructions

### Test Single Scene (Recommended First)
```bash
cd "c:\Users\victo\OneDrive\Desktop\uptop videos\manimations\module_2_define"
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene1_ImprovementOpportunities
```

### Render All Scenes
```bash
# Scene 1
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene1_ImprovementOpportunities

# Scene 2
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene2_ProjectScope

# Scene 3
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene3_ProjectCharter

# Scene 4
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene4_VoiceOfCustomer

# Scene 5
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene5_SIPOC

# Scene 6
..\.venv\Scripts\manim.exe -pqh module2_define_phase.py Scene6_Module2Closing
```

---

## 📝 Voiceover Timing Guide

### Scene 1: Improvement Opportunities (~35-40s)
```
0:00-0:03  Title appears: "Identifying Improvement Opportunities"
0:03-0:06  Subtitle: "Where to Look for Process Improvements"
0:06-0:09  Magnifying glass icon appears
0:09-0:12  "Key Areas to Examine" title
0:12-0:28  Five areas appear one by one (3s each):
           - Customer Complaints
           - Process Bottlenecks
           - Quality Defects
           - High Costs
           - Long Cycle Times
0:28-0:35  Pulse highlighting through each area
```

**Suggested Voiceover:**
> "In the Define phase, we start by identifying improvement opportunities in your organization. Look for customer complaints, process bottlenecks, quality defects, high costs, and long cycle times. These are your starting points for Six Sigma projects."

---

### Scene 2: Project Scope & Objectives (~40-45s)
```
0:00-0:03  Title: "Defining Project Scope & Objectives"
0:03-0:07  Target/bullseye appears
0:07-0:10  "Clear Scope Prevents" title
0:10-0:22  Four problems appear (3s each)
0:22-0:25  Transition
0:25-0:28  "SMART Objectives" title
0:28-0:40  SMART items appear (2.5s each)
```

**Suggested Voiceover:**
> "Defining clear scope and objectives is critical to project success. Without it, you risk scope creep, wasted resources, unclear deliverables, and missed deadlines. Use SMART criteria: make your objectives Specific, Measurable, Achievable, Relevant, and Time-bound."

---

### Scene 3: Project Charter (~35-40s)
```
0:00-0:03  Title: "Project Charter"
0:03-0:06  Subtitle: "The Foundation of Your Project"
0:06-0:10  Document icon appears
0:10-0:13  "Key Components" title
0:13-0:32  Three components expand (6s each):
           - Problem Statement
           - Project Goals
           - Stakeholders
0:32-0:35  All components highlighted
```

**Suggested Voiceover:**
> "The Project Charter is your project's foundation document. It includes three key components: the problem statement, which defines what needs to be fixed; project goals, which describe what success looks like; and stakeholders, identifying who is involved in the project."

---

### Scene 4: Voice of Customer & CTQ (~45-50s)
```
0:00-0:03  Title: "Voice of Customer (VoC)"
0:03-0:06  Subtitle: "Understanding Customer Needs"
0:06-0:10  Customer icon with speech bubble
0:10-0:13  "Needs & Wants" text appears
0:13-0:16  Arrow to CTQ
0:16-0:20  CTQ box appears
0:20-0:28  Three CTQ characteristics (2.5s each)
0:28-0:32  "Example" label
0:32-0:36  VoC example: "Fast service"
0:36-0:40  Arrow
0:40-0:43  CTQ example: "Wait time < 5 minutes"
```

**Suggested Voiceover:**
> "Voice of Customer captures what customers need and want. We translate these qualitative statements into Critical to Quality requirements that are measurable, specific, and actionable. For example, when a customer says 'fast service,' we convert that to 'wait time less than 5 minutes.'"

---

### Scene 5: SIPOC Diagram (~50-55s)
```
0:00-0:03  Title: "SIPOC Diagram"
0:03-0:06  Subtitle: "High-Level Process Mapping"
0:06-0:26  Five SIPOC boxes appear (4s each):
           S - Suppliers
           I - Inputs
           P - Process
           O - Outputs
           C - Customers
0:26-0:30  Arrows connect boxes
0:30-0:36  Process box highlighted
0:36-0:40  "Benefits" title
0:40-0:50  Three benefits appear (3s each)
```

**Suggested Voiceover:**
> "SIPOC is a high-level process mapping tool. It stands for Suppliers, Inputs, Process, Outputs, and Customers. This simple diagram creates a common understanding of process boundaries, identifies key stakeholders, and ensures everyone is aligned on what the process includes."

---

### Scene 6: Module 2 Closing (~25-30s)
```
0:00-0:03  Title: "Module 2 Complete!"
0:03-0:06  Checkmark appears
0:06-0:09  Summary text
0:09-0:21  Five topics appear (2.5s each)
0:21-0:25  Next module teaser
```

**Suggested Voiceover:**
> "Congratulations! You've completed Module 2 and learned the Define phase of DMAIC. You now know how to identify opportunities, define scope and objectives, create a project charter, capture voice of customer, and map processes with SIPOC. Next up: Module 3, where we'll explore the Measure phase."

---

## ✅ Quality Checklist

Before final export:
- [x] Font sizes reduced for better fit
- [x] Timing extended for voiceover
- [x] Visual elements scaled appropriately
- [x] Adequate pauses between animations
- [x] Scene 1 tested and verified
- [ ] All scenes rendered at 1080p60
- [ ] Voiceover recorded and synced
- [ ] Final video concatenated

---

## 🎯 Next Steps

1. **Render remaining scenes** (2-6)
2. **Review each video** for timing and fit
3. **Record voiceovers** using the scripts above
4. **Sync audio** with video
5. **Concatenate** all scenes into final module video
6. **Export** at 1080p60

---

## 📁 File Locations

**Python file:** `module2_define_phase.py`
**Config file:** `../config.py` (updated globally)
**Output videos:** `media/videos/module2_define_phase/1080p60/`

---

**All changes applied successfully!** The module is now perfectly paced for voiceover narration with content that fits comfortably on screen. 🎉
