---
title: "SDL_HINT_PS2_GS_MODE(3)"
name: "sdl_hint_ps2_gs_mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_ps2_gs_mode/"
description: "SDL_HINT_PS2_GS_MODE – A variable controlling the video mode of the console."
---

<p>SDL_HINT_PS2_GS_MODE – A variable controlling the video mode of the console.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_PS2_GS_MODE    "SDL_PS2_GS_MODE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;&quot;: Console-native. (default)</p>
<p>• &quot;NTSC&quot;: 60hz region.</p>
<p>• &quot;PAL&quot;: 50hz region.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
