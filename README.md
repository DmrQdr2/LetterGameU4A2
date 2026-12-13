# Cosmic Particle Typist
 
A full-screen typing toy built for BTEC Level 3 Unit 4 (Programming), Assignment 2. Every key you press spawns a glowing letter and a burst of particles against a scrolling starfield, and typing fast enough builds a combo that escalates through colour tiers.
 
## What it does
 
- A warp-speed starfield runs continuously in the background, with stars streaking outward from the centre of the screen and looping back once they pass the camera.
- Pressing any printable key spawns that character on screen in a random position, random font, and random glow colour, with a soft four-way glow effect behind the solid black letter. The letter shrinks and fades out over time instead of just disappearing.
- Each keypress also fires a burst of 20 particles outward from that position, which fade and get removed once their lifespan runs out.
- A combo counter increases every time two keys are pressed within 2 seconds of each other, and resets if you pause for longer than that. The combo text changes colour as it climbs, from cyan at low combos up to a flashing rainbow outline once it passes 1000.
- Active letters and particles are both capped (16 letters, 150 particles) and the oldest ones are dropped once the cap is hit, so a long typing streak doesn't slow the game down or use unbounded memory.
 
## Controls
 
- Any printable key: spawn a letter and particles, build your combo.
- `Esc`: exit full-screen mode.
 
## Built with
 
- Python
- Tkinter for the window, canvas, and all rendering
- The standard library only (`random`, `math`, `time`) – no external dependencies
 
## Running it locally
 
```
git clone https://github.com/DmrQdr2/LetterGameU4A2.git
cd LetterGameU4A2
python game.py
```
 
Requires Python 3 with Tkinter available (Tkinter ships with most standard Python installs; on some Linux distributions you may need to install `python3-tk` separately).
 
## The interesting problem
 
The actual challenge wasn't the visuals, it was keeping the frame rate steady under a fast typing streak. Everything is redrawn on a fixed 33ms timer rather than redrawing on every event, and both the letters list and the particles list are capped and trimmed rather than left to grow for the life of the session. Without that, a long combo would eventually start lagging as more and more objects piled up on the canvas.
