---
title: "SDL_GL_SwapWindow(3)"
name: "sdl_gl_swapwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_swapwindow/"
description: "SDL_GL_SwapWindow – Update a window with OpenGL rendering."
---

<p>SDL_GL_SwapWindow – Update a window with OpenGL rendering.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_SwapWindow(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>This is used with double-buffered OpenGL contexts, which are the default.</p>
<p>On macOS, make sure you bind 0 to the draw framebuffer before swapping the window, otherwise nothing will happen. If you aren't using glBindFramebuffer(), this is the default and you won't have to do anything extra.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
