---
title: "SDL_HINT_VIDEO_MATCH_EXCLUSIVE_MODE_ON_MOVE(3)"
name: "sdl_hint_video_match_exclusive_mode_on_move"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_match_exclusive_mode_on_move/"
description: "SDL_HINT_VIDEO_MATCH_EXCLUSIVE_MODE_ON_MOVE – A variable controlling whether SDL will attempt to automatically set the destination display to a mode most closely matching that of the previous display if an exclusive fullscreen window is moved onto it."
---

<p>SDL_HINT_VIDEO_MATCH_EXCLUSIVE_MODE_ON_MOVE – A variable controlling whether SDL will attempt to automatically set the destination display to a mode most closely matching that of the previous display if an exclusive fullscreen window is moved onto it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_MATCH_EXCLUSIVE_MODE_ON_MOVE "SDL_VIDEO_MATCH_EXCLUSIVE_MODE_ON_MOVE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will not attempt to automatically set a matching mode on the destination display. If an exclusive fullscreen window is moved to a new display, the window will become fullscreen desktop.</p>
<p>• &quot;1&quot;: SDL will attempt to automatically set a mode on the destination display that most closely matches the mode of the display that the exclusive fullscreen window was previously on. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
