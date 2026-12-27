---
title: "SDL_GetWindowID(3)"
name: "sdl_getwindowid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowid/"
description: "SDL_GetWindowID – Get the numeric ID of a window."
---

<p>SDL_GetWindowID – Get the numeric ID of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_WindowID SDL_GetWindowID(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>The numeric ID is what <b>SDL_WindowEvent</b> references, and is necessary to map these events to specific <b>SDL_Window</b> objects.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the ID of the window on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowFromID</b>(3)</p>
