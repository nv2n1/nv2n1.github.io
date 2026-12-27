---
title: "SDL_SetRelativeMouseTransform(3)"
name: "sdl_setrelativemousetransform"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrelativemousetransform/"
description: "SDL_SetRelativeMouseTransform – Set a user-defined function by which to transform relative mouse inputs."
---

<p>SDL_SetRelativeMouseTransform – Set a user-defined function by which to transform relative mouse inputs.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_SetRelativeMouseTransform(SDL_MouseMotionTransformCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This overrides the relative system scale and relative speed scale hints. Should be called prior to enabling relative mouse mode, fails otherwise.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>a callback used to transform relative mouse motion, or NULL for default behavior.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that will be passed to <b>callback</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
