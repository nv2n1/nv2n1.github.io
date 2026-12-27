---
title: "SDL_SetWindowMouseGrab(3)"
name: "sdl_setwindowmousegrab"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowmousegrab/"
description: "SDL_SetWindowMouseGrab – Set a window's mouse grab mode."
---

<p>SDL_SetWindowMouseGrab – Set a window's mouse grab mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowMouseGrab(SDL_Window *window, bool grabbed);</code></pre><h2>DESCRIPTION</h2>
<p>Mouse grab confines the mouse cursor to the window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which the mouse grab mode should be set.</dd> 
<dt><i>grabbed</i></dt> 
<dd>this is true to grab mouse, and false to release.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowMouseRect</b>(3), <b>SDL_SetWindowMouseRect</b>(3), <b>SDL_SetWindowKeyboardGrab</b>(3)</p>
