# Module 2 Scene Notes

## Interactive Elements by Scene

### Scene 1: Improvement Opportunities
**Interactive Features:**
- Magnifying glass creation animation
- Sequential appearance of 5 key areas with icons
- Pulse/highlight effect cycling through each item
- Icon scaling on appearance

**Timing:**
- Title: 1s
- Icon creation: 1.5s
- Each area: 0.9s (5 areas = 4.5s)
- Highlight cycle: 3s
- Total: ~10s

### Scene 2: Project Scope
**Interactive Features:**
- Concentric circles (target) growing from center
- Problems list with X marks
- Transform to SMART objectives
- Sequential letter + word appearance

**Timing:**
- Title + target: 2s
- Problems: 3s
- Transition: 0.5s
- SMART: 3s
- Total: ~8.5s

### Scene 3: Project Charter
**Interactive Features:**
- Document icon with line-by-line creation
- Expandable component boxes
- Fill opacity changes on interaction
- Stroke highlighting at end

**Timing:**
- Title + document: 2.5s
- 3 components (expand): 4.5s
- Final highlight: 1s
- Total: ~8s

### Scene 4: Voice of Customer
**Interactive Features:**
- Customer icon build-up
- Speech bubble with text
- Arrow growth animation
- CTQ box expansion
- Real example transformation

**Timing:**
- Title + customer: 2.5s
- VoC to CTQ: 3s
- Example: 3s
- Total: ~8.5s

### Scene 5: SIPOC
**Interactive Features:**
- 5 boxes appearing sequentially
- Letter, word, question layered appearance
- Arrow connections between boxes
- Process box highlight (center focus)
- Benefits list

**Timing:**
- Title: 1.5s
- 5 SIPOC boxes: 5s
- Arrows: 1.5s
- Highlight: 1s
- Benefits: 2s
- Total: ~11s

### Scene 6: Closing
**Interactive Features:**
- Title write animation
- Checkmark scale-in
- Topic list with checkmarks
- Next module teaser

**Timing:**
- Title + checkmark: 2s
- Topics: 2.5s
- Next module: 1s
- Total: ~5.5s

## Animation Techniques Used

### Entrance Animations
- `Write()` - For text that appears to be written
- `FadeIn()` - Smooth fade with optional shift
- `Create()` - For shapes and lines
- `GrowFromCenter()` - For circles and symmetric shapes
- `GrowArrow()` - For directional arrows

### Emphasis Animations
- `scale()` - Size changes for emphasis
- `set_color()` - Color changes
- `set_stroke()` - Border highlighting
- `set_fill()` - Opacity changes

### Transitions
- `LaggedStart()` - Sequential animations with delay
- `Transform()` - Morphing between objects
- `FadeOut()` - Smooth exits

## Color Usage Strategy

### Primary Red (#C41E3A)
- Main titles
- Key icons
- Important boxes
- Primary emphasis

### Accent Red (#E63946)
- Secondary highlights
- Interactive elements
- Arrows and connectors
- Hover states

### Dark Grey (#2B2D42)
- Body text
- Descriptions
- Questions
- Supporting content

### Medium Grey (#8D99AE)
- Subtle elements
- Document lines
- Less important text

## Voiceover Sync Points

### Scene 1
- 0:00 - "In the Define phase, we start by identifying improvement opportunities"
- 0:03 - "Look for customer complaints, process bottlenecks..."
- 0:08 - "These are your starting points for Six Sigma projects"

### Scene 2
- 0:00 - "Defining clear scope and objectives is critical"
- 0:03 - "Without it, you risk scope creep and wasted resources"
- 0:06 - "Use SMART criteria: Specific, Measurable, Achievable, Relevant, Time-bound"

### Scene 3
- 0:00 - "The Project Charter is your project's foundation"
- 0:03 - "It includes the problem statement, project goals, and key stakeholders"
- 0:07 - "This document aligns everyone on the project's purpose"

### Scene 4
- 0:00 - "Voice of Customer captures what customers need and want"
- 0:03 - "We translate these into Critical to Quality requirements"
- 0:06 - "For example, 'fast service' becomes 'wait time less than 5 minutes'"

### Scene 5
- 0:00 - "SIPOC is a high-level process mapping tool"
- 0:03 - "It stands for Suppliers, Inputs, Process, Outputs, and Customers"
- 0:08 - "This creates a common understanding of process boundaries"

## Tips for Rendering

1. **Test First**: Render at low quality (-pql) to check timing
2. **Scene by Scene**: Render individually to catch errors early
3. **Check Alignment**: Ensure text doesn't overflow on different screens
4. **Color Contrast**: Verify red text is readable on white background
5. **Timing**: Each scene should be 8-12 seconds for good pacing

## Customization Options

### To adjust timing:
- Change `run_time` parameters in animations
- Adjust `wait()` durations between animations
- Modify `lag_ratio` in LaggedStart animations

### To modify colors:
- Edit values in `config.py`
- All scenes will automatically update

### To change layout:
- Adjust `buff` parameters for spacing
- Modify position methods (.to_edge, .next_to, etc.)
- Change `TITLE_Y_POS` and similar constants in config.py
