---
title: "SDL_SetWindowMouseRect(3)"
name: "sdl_setwindowmouserect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowmouserect/"
description: "SDL_SetWindowMouseRect – Confines the cursor to the specified area of a window."
---

<p>SDL_SetWindowMouseRect – Confines the cursor to the specified area of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowMouseRect(SDL_Window *window, const SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>Note that this does NOT grab the cursor, it only defines the area a cursor is restricted to when the window has mouse focus.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window that will be associated with the barrier.</dd> 
<dt><i>rect</i></dt> 
<dd>a rectangle area in window-relative coordinates. If NULL the barrier for the specified window will be destroyed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowMouseRect</b>(3), <b>SDL_GetWindowMouseGrab</b>(3), <b>SDL_SetWindowMouseGrab</b>(3)</p>
