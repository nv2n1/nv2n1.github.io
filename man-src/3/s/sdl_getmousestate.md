---
title: "sdl_getmousestate(3)"
name: "sdl_getmousestate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmousestate/"
description: "SDL_GetMouseState – Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position."
---

<p>SDL_GetMouseState – Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_MouseButtonFlags SDL_GetMouseState(float *x, float *y);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the cached synchronous state as SDL understands it from the last pump of the event queue.</p>
<p>To query the platform for immediate asynchronous state, use <b>SDL_GetGlobalMouseState</b>.</p>
<p>Passing non-NULL pointers to <b>x</b> or <b>y</b> will write the destination with respective x or y coordinates relative to the focused window.</p>
<p>In Relative Mode, the SDL-cursor's position usually contradicts the platform-cursor's position as manually calculated from <b>SDL_GetGlobalMouseState</b>() and <b>SDL_GetWindowPosition</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>a pointer to receive the SDL-cursor's x-position from the focused window's top left corner, can be NULL if unused.</dd> 
<dt><i>y</i></dt> 
<dd>a pointer to receive the SDL-cursor's y-position from the focused window's top left corner, can be NULL if unused.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 32-bit bitmask of the button state that can be bitwise-compared against the <b>SDL_BUTTON_MASK</b>(X) macro.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGlobalMouseState</b>(3), <b><a href="/docs/linux/man/3-sdl_getrelativemousestate/">SDL_GetRelativeMouseState</a></b>(3)</p>
