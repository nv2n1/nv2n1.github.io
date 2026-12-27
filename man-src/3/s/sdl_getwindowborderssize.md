---
title: "SDL_GetWindowBordersSize(3)"
name: "sdl_getwindowborderssize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowborderssize/"
description: "SDL_GetWindowBordersSize – Get the size of a window's borders (decorations) around the client area."
---

<p>SDL_GetWindowBordersSize – Get the size of a window's borders (decorations) around the client area.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowBordersSize(SDL_Window *window, int *top, int *left, int *bottom, int *right);</code></pre><h2>DESCRIPTION</h2>
<p>Note: If this function fails (returns false), the size values will be initialized to 0, 0, 0, 0 (if a non-NULL pointer is provided), as if the window in question was borderless.</p>
<p>Note: This function may fail on systems where the window has not yet been decorated by the display server (for example, immediately after calling <b>SDL_CreateWindow</b>). It is recommended that you wait at least until the window has been presented and composited, so that the window system has a chance to decorate the window and provide the border dimensions to SDL.</p>
<p>This function also returns false if getting the information is not supported.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query the size values of the border (decorations) from.</dd> 
<dt><i>top</i></dt> 
<dd>pointer to variable for storing the size of the top border; NULL is permitted.</dd> 
<dt><i>left</i></dt> 
<dd>pointer to variable for storing the size of the left border; NULL is permitted.</dd> 
<dt><i>bottom</i></dt> 
<dd>pointer to variable for storing the size of the bottom border; NULL is permitted.</dd> 
<dt><i>right</i></dt> 
<dd>pointer to variable for storing the size of the right border; NULL is permitted.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowSize</b>(3)</p>
