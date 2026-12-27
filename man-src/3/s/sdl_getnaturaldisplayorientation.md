---
title: "SDL_GetNaturalDisplayOrientation(3)"
name: "sdl_getnaturaldisplayorientation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnaturaldisplayorientation/"
description: "SDL_GetNaturalDisplayOrientation – Get the orientation of a display when it is unrotated."
---

<p>SDL_GetNaturalDisplayOrientation – Get the orientation of a display when it is unrotated.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_DisplayOrientation SDL_GetNaturalDisplayOrientation(SDL_DisplayID displayID);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_DisplayOrientation</b> enum value of the display, or <b>SDL_ORIENTATION_UNKNOWN</b> if it isn't available.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplays</b>(3)</p>
