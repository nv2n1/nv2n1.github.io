---
title: "SDL_HINT_PS2_GS_PROGRESSIVE(3)"
name: "sdl_hint_ps2_gs_progressive"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_ps2_gs_progressive/"
description: "SDL_HINT_PS2_GS_PROGRESSIVE – A variable controlling whether the signal is interlaced or progressive."
---

<p>SDL_HINT_PS2_GS_PROGRESSIVE – A variable controlling whether the signal is interlaced or progressive.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_PS2_GS_PROGRESSIVE    "SDL_PS2_GS_PROGRESSIVE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Image is interlaced. (default)</p>
<p>• &quot;1&quot;: Image is progressive.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
