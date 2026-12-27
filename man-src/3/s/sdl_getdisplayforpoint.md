---
title: "SDL_GetDisplayForPoint(3)"
name: "sdl_getdisplayforpoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplayforpoint/"
description: "SDL_GetDisplayForPoint – Get the display containing a point."
---

<p>SDL_GetDisplayForPoint – Get the display containing a point.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_DisplayID SDL_GetDisplayForPoint(const SDL_Point *point);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>point</i></dt> 
<dd>the point to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the instance ID of the display containing the point or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplayBounds</b>(3), <b>SDL_GetDisplays</b>(3)</p>
