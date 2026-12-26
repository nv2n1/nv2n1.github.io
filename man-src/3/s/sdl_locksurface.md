---
title: "sdl_locksurface(3)"
name: "sdl_locksurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_locksurface/"
description: "SDL_LockSurface – Set up a surface for directly accessing the pixels."
---

<p>SDL_LockSurface – Set up a surface for directly accessing the pixels.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_LockSurface(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>Between calls to <b>SDL_LockSurface</b>() / <b>SDL_UnlockSurface</b>(), you can write to and read from <b>surface-&gt;pixels</b>, using the pixel format stored in <b>surface-&gt;format</b>. Once you are done accessing the surface, you should use <b>SDL_UnlockSurface</b>() to release it.</p>
<p>Not all surfaces require locking. If <b>SDL_MUSTLOCK(surface)</b> evaluates to 0, then you can read and write to the surface at any time, and the pixel format of the surface will not change.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be locked.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces. The locking referred to by this function is making the pixels available for direct access, not thread-safe locking.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MUSTLOCK</b>(3), <b><a href="/docs/linux/man/3-sdl_unlocksurface/">SDL_UnlockSurface</a></b>(3)</p>
