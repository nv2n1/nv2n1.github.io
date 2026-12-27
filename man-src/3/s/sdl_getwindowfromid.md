---
title: "SDL_GetWindowFromID(3)"
name: "sdl_getwindowfromid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowfromid/"
description: "SDL_GetWindowFromID – Get a window from a stored ID."
---

<p>SDL_GetWindowFromID – Get a window from a stored ID.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window * SDL_GetWindowFromID(SDL_WindowID id);</code></pre><h2>DESCRIPTION</h2>
<p>The numeric ID is what <b>SDL_WindowEvent</b> references, and is necessary to map these events to specific <b>SDL_Window</b> objects.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>the ID of the window.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the window associated with <b>id</b> or NULL if it doesn't exist; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowID</b>(3)</p>
