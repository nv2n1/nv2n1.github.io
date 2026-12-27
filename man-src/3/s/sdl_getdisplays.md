---
title: "SDL_GetDisplays(3)"
name: "sdl_getdisplays"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplays/"
description: "SDL_GetDisplays – Get a list of currently connected displays."
---

<p>SDL_GetDisplays – Get a list of currently connected displays.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_DisplayID * SDL_GetDisplays(int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of displays returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of display instance IDs or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
