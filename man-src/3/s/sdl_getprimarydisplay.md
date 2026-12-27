---
title: "SDL_GetPrimaryDisplay(3)"
name: "sdl_getprimarydisplay"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getprimarydisplay/"
description: "SDL_GetPrimaryDisplay – Return the primary display."
---

<p>SDL_GetPrimaryDisplay – Return the primary display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_DisplayID SDL_GetPrimaryDisplay(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the instance ID of the primary display on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplays</b>(3)</p>
