<p align="center">
  <a href="https://www.youtube.com/@claudeworkflows"><img src="images/hero.png" alt="Vox style edits. A free skill for Claude: give it a topic, get a cutout video that never stands still." width="100%"></a>
</p>

<p align="center">
  <a href="https://github.com/ClaudeWorkflows/claude-vox-style-edit/raw/main/vox-style-edit.zip"><img src="images/button-download.png" alt="Download the skill" height="52"></a>
  &nbsp;
  <a href="https://www.youtube.com/@claudeworkflows"><img src="images/button-youtube.png" alt="Watch on YouTube" height="52"></a>
</p>

<h1 align="center">Vox style edits, made by Claude</h1>

<p align="center">
Real photos and old paintings, cut out on bold colour.<br>
Snap zooms, camera shutters, flashes and falling prints, all cut to the voice.
</p>

<p align="center">
  <a href="#see-what-it-makes">Demos</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#set-it-up-once">Setup</a> ·
  <a href="#make-your-first-video">First video</a> ·
  <a href="#questions-people-ask">Questions</a> ·
  <a href="https://www.youtube.com/@claudeworkflows">YouTube channel</a>
</p>

## See what it makes

**Click a video to watch it with sound.**

<table>
  <tr>
    <td width="33%"><a href="https://claudeworkflows.github.io/claude-vox-style-edit/demos/moon.mp4"><img src="images/moon.webp" alt="The Moon is leaving us" width="100%"></a></td>
    <td width="33%"><a href="https://claudeworkflows.github.io/claude-vox-style-edit/demos/octopus.mp4"><img src="images/octopus.webp" alt="Three hearts" width="100%"></a></td>
    <td width="33%"><a href="https://claudeworkflows.github.io/claude-vox-style-edit/demos/venice.mp4"><img src="images/venice.webp" alt="The city on a forest" width="100%"></a></td>
  </tr>
  <tr>
    <td align="center"><b>The Moon is leaving us</b></td>
    <td align="center"><b>Three hearts</b></td>
    <td align="center"><b>The city on a forest</b></td>
  </tr>
  <tr>
    <td><a href="https://claudeworkflows.github.io/claude-vox-style-edit/demos/coffee.mp4"><img src="images/coffee.webp" alt="What coffee really does" width="100%"></a></td>
    <td><a href="https://claudeworkflows.github.io/claude-vox-style-edit/demos/ai-writing.mp4"><img src="images/ai-writing.webp" alt="One word at a time" width="100%"></a></td>
    <td valign="middle" align="center"><b>Yours next.</b><br><br>Any topic with a surprise in it works.</td>
  </tr>
  <tr>
    <td align="center"><b>What coffee really does</b></td>
    <td align="center"><b>One word at a time</b></td>
    <td></td>
  </tr>
</table>

It makes wide videos too:

<p align="center"><a href="https://claudeworkflows.github.io/claude-vox-style-edit/demos/eiffel-wide.mp4"><img src="images/eiffel-wide.webp" alt="The Eiffel Tower grows every summer, a wide video" width="80%"></a></p>

## How it works

<p align="center"><img src="images/how-it-works.png" alt="One sentence, the script, real pictures, the voice, the finished video" width="100%"></p>

Claude stops twice and waits for your yes: once for the script, and once for the first scene. It asks before it downloads pictures.

You also get:

- **Thumbnail pictures without words**, taken from any second of the video
- **Cut-outs with a see-through background**, ready for any other design
- **Tall or wide**, at 60 pictures a second
- **Twelve sound effects**, made for this skill and free to use

## Set it up once

It runs in [Claude Code](https://claude.com/product/claude-code) on your own computer. It was made and tested on a Mac. You need [Node](https://nodejs.org), [Python](https://www.python.org) and [ffmpeg](https://ffmpeg.org).

**1. Add the skill.** Open Claude Code and paste this:

```
Install the vox-style-edit skill from https://github.com/ClaudeWorkflows/claude-vox-style-edit into my skills folder, then run its setup script and tell me what my computer still needs.
```

**2. Say yes to the setup.** Claude puts the drawing and photo tools in a folder of their own. The first photo cut-out also downloads its models, so it takes longer.

<details>
<summary>I'd rather do it by hand</summary>
<br>

```bash
git clone https://github.com/ClaudeWorkflows/claude-vox-style-edit
mkdir -p ~/.claude/skills
cp -r claude-vox-style-edit/vox-style-edit ~/.claude/skills/
bash ~/.claude/skills/vox-style-edit/scripts/setup.sh install
```

</details>

## Make your first video

Open a new chat in Claude Code and write:

```
Make a Vox style edit about why the sea is salty. 15 seconds, tall.
```

Then try your own topic. Some prompts to copy:

```
Make a wide Vox style edit about how paper money started. 20 seconds. I will record the voice.
```
```
Here is my script. Turn it into a Vox style edit and show me the first scene before you do the rest.
```
```
Give me five thumbnail pictures without words from this video.
```

## Get a better result

| Do this | Why |
|---|---|
| Pick a topic with a surprise | "The Moon is leaving us" beats "Facts about the Moon" |
| Record the voice in one go, in a quiet room | Every zoom and cut lands on a word you say |
| Say what you see, and when | "At second 4 the label covers the face" works better than "make it better" |
| If it feels like slides, say so | Claude adds zooms and cuts, not more objects |
| Listen once before you post | Claude checks the timing and loudness, but it can't hear |

## Questions people ask

**Where do the pictures come from?** Wikimedia Commons, and only pictures marked public domain or CC0. Claude writes down the source of each one.

**Is a voice included?** No. Record your own, or let Claude use a voice tool you have connected.

**Is music included?** No. Add a track you have the rights to, and Claude mixes it under the voice.

**Which language can I speak?** Finding the time of each word works with English recordings.

## Made by Claude Workflows

New Claude workflows every week, shown step by step. If this skill saved you time, subscribe and star this page so more people find it.

<p>
  <a href="https://www.youtube.com/@claudeworkflows?sub_confirmation=1"><b>▶ Subscribe to Claude Workflows on YouTube</b></a>
</p>

Made a video with it? Tell me about it in the comments there. I'd love to see it.

<sub>Free to use, change and share under the <a href="LICENSE">MIT License</a>. The fonts have <a href="vox-style-edit/engine/fonts/LICENSE.txt">their own free license</a>, and the voices and music in the demo videos are not part of it. "Vox style" describes the look; this is not made by Vox.</sub>
