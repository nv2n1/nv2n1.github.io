---
title: "SDL_CreateWindowAndRenderer(3)"
name: "sdl_createwindowandrenderer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createwindowandrenderer/"
description: "SDL_CreateWindowAndRenderer – Create a window and default renderer."
---

<p>SDL_CreateWindowAndRenderer – Create a window and default renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_CreateWindowAndRenderer(const char *title, int width, int height, SDL_WindowFlags window_flags, SDL_Window **window, SDL_Renderer **renderer);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>title</i></dt> 
<dd>the title of the window, in UTF-8 encoding.</dd> 
<dt><i>width</i></dt> 
<dd>the width of the window.</dd> 
<dt><i>height</i></dt> 
<dd>the height of the window.</dd> 
<dt><i>window_flags</i></dt> 
<dd>the flags used to create the window (see <b>SDL_CreateWindow</b>()).  </dd> 
<dt><i>window</i></dt> 
<dd>a pointer filled with the window, or NULL on error.</dd> 
<dt><i>renderer</i></dt> 
<dd>a pointer filled with the renderer, or NULL on error.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRenderer</b>(3), <b>SDL_CreateWindow</b>(3)</p>
