---
title: "SDL_GetDesktopDisplayMode(3)"
name: "sdl_getdesktopdisplaymode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdesktopdisplaymode/"
description: "SDL_GetDesktopDisplayMode – Get information about the desktop's display mode."
---

<p>SDL_GetDesktopDisplayMode – Get information about the desktop's display mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
const SDL_DisplayMode * SDL_GetDesktopDisplayMode(SDL_DisplayID displayID);</code></pre><h2>DESCRIPTION</h2>
<p>There's a difference between this function and <b>SDL_GetCurrentDisplayMode</b>() when SDL runs fullscreen and has changed the resolution. In that case this function will return the previous native display mode, and not the current display mode.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>*) Returns a pointer to the desktop display mode or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCurrentDisplayMode</b>(3), <b>SDL_GetDisplays</b>(3)</p>
