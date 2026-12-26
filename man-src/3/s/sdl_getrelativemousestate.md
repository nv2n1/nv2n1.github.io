---
title: "sdl_getrelativemousestate(3)"
name: "sdl_getrelativemousestate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrelativemousestate/"
description: "SDL_GetRelativeMouseState – Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call."
---

<p>SDL_GetRelativeMouseState – Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_MouseButtonFlags SDL_GetRelativeMouseState(float *x, float *y);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the cached synchronous state as SDL understands it from the last pump of the event queue.</p>
<p>To query the platform for immediate asynchronous state, use <b>SDL_GetGlobalMouseState</b>.</p>
<p>Passing non-NULL pointers to <b>x</b> or <b>y</b> will write the destination with respective x or y deltas accumulated since the last call to this function (or since event initialization).</p>
<p>This function is useful for reducing overhead by processing relative mouse inputs in one go per-frame instead of individually per-event, at the expense of losing the order between events within the frame (e.g. quickly pressing and releasing a button within the same frame).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>a pointer to receive the x mouse delta accumulated since last call, can be NULL if unused.</dd> 
<dt><i>y</i></dt> 
<dd>a pointer to receive the y mouse delta accumulated since last call, can be NULL if unused.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 32-bit bitmask of the button state that can be bitwise-compared against the <b>SDL_BUTTON_MASK</b>(X) macro.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_getmousestate/">SDL_GetMouseState</a></b>(3), <b>SDL_GetGlobalMouseState</b>(3)</p>
