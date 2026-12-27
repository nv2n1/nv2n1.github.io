---
title: "SDL_GetDisplayName(3)"
name: "sdl_getdisplayname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplayname/"
description: "SDL_GetDisplayName – Get the name of a display in UTF-8 encoding."
---

<p>SDL_GetDisplayName – Get the name of a display in UTF-8 encoding.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
const char * SDL_GetDisplayName(SDL_DisplayID displayID);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of a display or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplays</b>(3)</p>
