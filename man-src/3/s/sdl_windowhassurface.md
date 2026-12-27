---
title: "SDL_WindowHasSurface(3)"
name: "sdl_windowhassurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowhassurface/"
description: "SDL_WindowHasSurface – Return whether the window has a surface associated with it."
---

<p>SDL_WindowHasSurface – Return whether the window has a surface associated with it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_WindowHasSurface(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if there is a surface associated with the window, or false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowSurface</b>(3)</p>
