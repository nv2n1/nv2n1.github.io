---
title: "SDL_GetMouseFocus(3)"
name: "sdl_getmousefocus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmousefocus/"
description: "SDL_GetMouseFocus – Get the window which currently has mouse focus."
---

<p>SDL_GetMouseFocus – Get the window which currently has mouse focus.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_Window * SDL_GetMouseFocus(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the window with mouse focus.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
