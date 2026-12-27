---
title: "SDL_GetWindows(3)"
name: "sdl_getwindows"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindows/"
description: "SDL_GetWindows – Get a list of valid windows."
---

<p>SDL_GetWindows – Get a list of valid windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window ** SDL_GetWindows(int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of windows returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of <b>SDL_Window</b> pointers or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
