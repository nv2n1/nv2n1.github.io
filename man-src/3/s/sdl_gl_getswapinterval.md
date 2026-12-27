---
title: "SDL_GL_GetSwapInterval(3)"
name: "sdl_gl_getswapinterval"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_getswapinterval/"
description: "SDL_GL_GetSwapInterval – Get the swap interval for the current OpenGL context."
---

<p>SDL_GL_GetSwapInterval – Get the swap interval for the current OpenGL context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_GetSwapInterval(int *interval);</code></pre><h2>DESCRIPTION</h2>
<p>If the system can't determine the swap interval, or there isn't a valid current context, this function will set *interval to 0 as a safe default.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>interval</i></dt> 
<dd>output interval value. 0 if there is no vertical retrace synchronization, 1 if the buffer swap is synchronized with the vertical retrace, and -1 if late swaps happen immediately instead of waiting for the next retrace.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GL_SetSwapInterval</b>(3)</p>
