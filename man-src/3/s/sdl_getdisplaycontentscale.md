---
title: "SDL_GetDisplayContentScale(3)"
name: "sdl_getdisplaycontentscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplaycontentscale/"
description: "SDL_GetDisplayContentScale – Get the content scale of a display."
---

<p>SDL_GetDisplayContentScale – Get the content scale of a display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
float SDL_GetDisplayContentScale(SDL_DisplayID displayID);</code></pre><h2>DESCRIPTION</h2>
<p>The content scale is the expected scale for content based on the DPI settings of the display. For example, a 4K display might have a 2.0 (200%) display scale, which means that the user expects UI elements to be twice as big on this display, to aid in readability.</p>
<p>After window creation, <b>SDL_GetWindowDisplayScale</b>() should be used to query the content scale factor for individual windows instead of querying the display for a window and calling this function, as the per-window content scale factor may differ from the base value of the display it is on, particularly on high-DPI and/or multi-monitor desktop configurations.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the content scale of the display, or 0.0f on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowDisplayScale</b>(3), <b>SDL_GetDisplays</b>(3)</p>
