---
title: "SDL_GetDisplayForRect(3)"
name: "sdl_getdisplayforrect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplayforrect/"
description: "SDL_GetDisplayForRect – Get the display primarily containing a rect."
---

<p>SDL_GetDisplayForRect – Get the display primarily containing a rect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_DisplayID SDL_GetDisplayForRect(const SDL_Rect *rect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>rect</i></dt> 
<dd>the rect to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the instance ID of the display entirely containing the rect or closest to the center of the rect on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplayBounds</b>(3), <b>SDL_GetDisplays</b>(3)</p>
