---
title: "SDL_GL_SetSwapInterval(3)"
name: "sdl_gl_setswapinterval"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_setswapinterval/"
description: "SDL_GL_SetSwapInterval – Set the swap interval for the current OpenGL context."
---

<p>SDL_GL_SetSwapInterval – Set the swap interval for the current OpenGL context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_SetSwapInterval(int interval);</code></pre><h2>DESCRIPTION</h2>
<p>Some systems allow specifying -1 for the interval, to enable adaptive vsync. Adaptive vsync works the same as vsync, but if you've already missed the vertical retrace for a given frame, it swaps buffers immediately, which might be less jarring for the user during occasional framerate drops. If an application requests adaptive vsync and the system does not support it, this function will fail and return false. In such a case, you should probably retry the call with 1 for the interval.</p>
<p>Adaptive vsync is implemented for some glX drivers with GLX_EXT_swap_control_tear, and for some Windows drivers with WGL_EXT_swap_control_tear.</p>
<p>Read more on the Khronos wiki: https://www.khronos.org/opengl/wiki/Swap_Interval#Adaptive_Vsync</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>interval</i></dt> 
<dd>0 for immediate updates, 1 for updates synchronized with the vertical retrace, -1 for adaptive vsync.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GL_GetSwapInterval</b>(3)</p>
