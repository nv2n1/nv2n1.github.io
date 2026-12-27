---
title: "SDL_GetDisplayUsableBounds(3)"
name: "sdl_getdisplayusablebounds"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplayusablebounds/"
description: "SDL_GetDisplayUsableBounds – Get the usable desktop area represented by a display, in screen coordinates."
---

<p>SDL_GetDisplayUsableBounds – Get the usable desktop area represented by a display, in screen coordinates.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetDisplayUsableBounds(SDL_DisplayID displayID, SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>This is the same area as <b>SDL_GetDisplayBounds</b>() reports, but with portions reserved by the system removed. For example, on Apple's macOS, this subtracts the area occupied by the menu bar and dock.</p>
<p>Setting a window to be fullscreen generally bypasses these unusable areas, so these are good guidelines for the maximum space available to a non-fullscreen window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd> 
<dt><i>rect</i></dt> 
<dd>the <b>SDL_Rect</b> structure filled in with the display bounds.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplayBounds</b>(3), <b>SDL_GetDisplays</b>(3)</p>
