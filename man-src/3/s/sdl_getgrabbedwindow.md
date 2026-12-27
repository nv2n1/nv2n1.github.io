---
title: "SDL_GetGrabbedWindow(3)"
name: "sdl_getgrabbedwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgrabbedwindow/"
description: "SDL_GetGrabbedWindow – Get the window that currently has an input grab enabled."
---

<p>SDL_GetGrabbedWindow – Get the window that currently has an input grab enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window * SDL_GetGrabbedWindow(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the window if input is grabbed or NULL otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowMouseGrab</b>(3), <b>SDL_SetWindowKeyboardGrab</b>(3)</p>
