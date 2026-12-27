---
title: "SDL_SetWindowTitle(3)"
name: "sdl_setwindowtitle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowtitle/"
description: "SDL_SetWindowTitle – Set the title of a window."
---

<p>SDL_SetWindowTitle – Set the title of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowTitle(SDL_Window *window, const char *title);</code></pre><h2>DESCRIPTION</h2>
<p>This string is expected to be in UTF-8 encoding.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd> 
<dt><i>title</i></dt> 
<dd>the desired window title in UTF-8 format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowTitle</b>(3)</p>
