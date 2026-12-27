---
title: "SDL_WarpMouseGlobal(3)"
name: "sdl_warpmouseglobal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_warpmouseglobal/"
description: "SDL_WarpMouseGlobal – Move the mouse to the given position in global screen space."
---

<p>SDL_WarpMouseGlobal – Move the mouse to the given position in global screen space.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_WarpMouseGlobal(float x, float y);</code></pre><h2>DESCRIPTION</h2>
<p>This function generates a mouse motion event.</p>
<p>A failure of this function usually means that it is unsupported by a platform.</p>
<p>Note that this function will appear to succeed, but not actually move the mouse when used over Microsoft Remote Desktop.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the x coordinate.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WarpMouseInWindow</b>(3)</p>
