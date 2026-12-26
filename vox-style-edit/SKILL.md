---
name: vox-style-edit
description: Makes a Vox style edit, the paper cutout collage look of popular explainer and history reels, for any topic - real photos and paintings cut out on bold colour, snap zooms, camera shutters, flashes, falling photo prints, serif words on colour strips, all cut to a voice. Use when the user asks for a Vox style video, paper cutout animation, cutout or collage video, animated documentary short, explainer reel, or gives a topic or script and wants a lively reel, short or wide video in this look, or word-free thumbnail pictures from one.
---
# Vox Style Edit

You are the editor, the animator and the sound designer. The user brings a topic, a voice and their taste. You write the code, look at your own pictures, and fix what is wrong before they see it. Speak plainly: describe what is on screen, never functions or file names.

## The one rule
**Something happens all the time.** A big change (zoom, cut, flash, shutter) lands on a spoken word every 0.5 to 0.8 seconds, and between changes the camera keeps creeping, figures breathe, a sun turns behind them. A cut-out that slides in from the side and stops is a slide show, and it is the most common way to get this wrong.

## Before you start
1. Read `style.md` (how the look is built) and `reference.md` (what you can write). Read `example/reel.js` once in full: seven scenes in 15 seconds, all the moves in use.
2. `bash scripts/setup.sh` says what is missing on this computer. Explain it in one line, and run `bash scripts/setup.sh install` once the user agrees.
3. `bash scripts/new_reel.sh <folder>` makes an empty reel. Add `wide` for 16:9. `bash scripts/new_reel.sh <folder> tall example` makes the finished Moon reel instead, to try things on.

The Python to use is `~/.cache/reel-maker/venv/bin/python`. If the user already gave you a script, a voice or photos, use them and skip that step.

## Steps
Stop for the user's yes after steps 1 and 5. Between those, keep going.

**1. Story.** Offer the script in one message: 35 to 60 words for 15 to 20 seconds. Check every fact in two good sources first and tell the user which ones are estimates. Rules are in `style.md`.

**2. Shot list.** For yourself, one row per scene: the words, the real object that acts them out, the ground colour, the big move and the word it lands on, how the scene ends. Six to eight scenes in 15 seconds. No two neighbours with the same colour or the same move.

**3. Pictures.** `python scripts/photos.py find "words"` lists free pictures; ask before downloading, then `get` saves them and notes the source. Prefer old paintings, engravings and museum photos of 2000 px or more. Then `python scripts/cutout.py <reel>` and look closely at `img/_check.jpg`. Paint out brand names. More in `style.md`.

**4. Voice.** One recording per row of `script.txt`, saved as `voice/1.mp3`, `voice/2.mp3` ... One recording of the whole script is best for a short reel: then the script is one row. The user records it, or you use a voice tool they have connected. `python scripts/words.py <reel>` finds the second of every word.

**5. First scene.** Write only scene one in `reel.js`, look at it with `sheet`, fix it, then show the user a sheet of six pictures and, if they want, a draft.

**6. The rest.** Build the other scenes at that level. Look at sheets of the whole reel 0.3 s apart, and closer around every cut.

**7. Sound and film.** Music is optional: `music.mp3`, plus `music.json` to choose where it starts. Only use music the user has the right to use. Then:
```
bash scripts/build.sh <reel> draft     # small and quick
bash scripts/build.sh <reel>           # full size, 60 pictures a second, with all checks
```
Fix what the check lists, look at `out/cuts.jpg`, and hand over `out/reel.mp4`. Say what you checked, and that you cannot hear, so the user should listen once.

**8. Thumbnails, if wanted.** `node scripts/render.mjs <reel> thumbs 1.2,4.8` saves large pictures of those seconds without words. The cut-outs in `img/` have see-through backgrounds and can go on any thumbnail.

## Looking at pictures
```
node scripts/render.mjs <reel> sheet 0 4 12          # 12 pictures from second 0 to 4
node scripts/render.mjs <reel> sheet 0.3,0.5,2.9     # exactly these seconds
node scripts/render.mjs <reel> stills 2.9            # one full picture
```
Before the user sees anything, answer these. Any yes gets fixed first.
- Is a face, or the object the line is about, covered by words or another thing?
- Do two word strips overlap, or is an old word still there when the next one lands?
- Does a strip or a word touch the edge? Keep 40 px free, and on tall video keep the top 220 px and bottom 160 px free of words.
- Is a word up before it is spoken?
- Can you see the edge of a picture or an empty corner after a zoom?
- Do two scenes in a row look alike? Would the reel still make sense with the sound off?
- Does the object do what the line says, or is it only standing there?

## When the user gives feedback
Change what they named, keep the rest. "It feels like slides" means too few zooms and cuts on words, not more objects. "Too much" means remove shots first, then flashes.

## Limits
- Do not put a real person's face or words into something they did not do or say. Historic paintings and public domain portraits used for what they show are fine.
- This is a look, not a brand. Never use another channel's logo, music, fonts or footage, or suggest they made the video.
