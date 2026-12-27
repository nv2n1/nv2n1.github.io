---
title: "SDL_GetWindowParent(3)"
name: "sdl_getwindowparent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowparent/"
description: "SDL_GetWindowParent – Get parent of a window."
---

<p>SDL_GetWindowParent – Get parent of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window * SDL_GetWindowParent(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the parent of the window on success or NULL if the window has no parent.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreatePopupWindow</b>(3)</p>
