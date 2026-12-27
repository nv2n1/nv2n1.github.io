---
title: "SDL_GetGlobalMouseState(3)"
name: "sdl_getglobalmousestate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getglobalmousestate/"
description: "SDL_GetGlobalMouseState – Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position."
---

<p>SDL_GetGlobalMouseState – Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_MouseButtonFlags SDL_GetGlobalMouseState(float *x, float *y);</code></pre><h2>DESCRIPTION</h2>
<p>This function immediately queries the platform for the most recent asynchronous state, more costly than retrieving SDL's cached state in <b>SDL_GetMouseState</b>().</p>
<p>Passing non-NULL pointers to <b>x</b> or <b>y</b> will write the destination with respective x or y coordinates relative to the desktop.</p>
<p>In Relative Mode, the platform-cursor's position usually contradicts the SDL-cursor's position as manually calculated from <b>SDL_GetMouseState</b>() and <b>SDL_GetWindowPosition</b>.</p>
<p>This function can be useful if you need to track the mouse outside of a specific window and <b>SDL_CaptureMouse</b>() doesn't fit your needs. For example, it could be useful if you need to track the mouse while dragging a window, where coordinates relative to a window might not be in sync at all times.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>a pointer to receive the platform-cursor's x-position from the desktop's top left corner, can be NULL if unused.</dd> 
<dt><i>y</i></dt> 
<dd>a pointer to receive the platform-cursor's y-position from the desktop's top left corner, can be NULL if unused.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 32-bit bitmask of the button state that can be bitwise-compared against the <b>SDL_BUTTON_MASK</b>(X) macro.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CaptureMouse</b>(3), <b><a href="/docs/linux/man/3-sdl_getmousestate/">SDL_GetMouseState</a></b>(3), <b>SDL_GetGlobalMouseState</b>(3)</p>
