---
title: "SDL_HINT_VIDEO_OFFSCREEN_SAVE_FRAMES(3)"
name: "sdl_hint_video_offscreen_save_frames"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_offscreen_save_frames/"
description: "SDL_HINT_VIDEO_OFFSCREEN_SAVE_FRAMES – A variable controlling whether the offscreen video driver saves output frames."
---

<p>SDL_HINT_VIDEO_OFFSCREEN_SAVE_FRAMES – A variable controlling whether the offscreen video driver saves output frames.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_OFFSCREEN_SAVE_FRAMES "SDL_VIDEO_OFFSCREEN_SAVE_FRAMES"</code></pre><h2>DESCRIPTION</h2>
<p>This only saves frames that are generated using software rendering, not accelerated OpenGL rendering.</p>
<p>• &quot;0&quot;: Video frames are not saved to disk. (default)</p>
<p>• &quot;1&quot;: Video frames are saved to files in the format <b></b>&quot;<b>SDL_windowX</b>-Y.bmp&quot;, where X is the window ID, and Y is the frame number.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
