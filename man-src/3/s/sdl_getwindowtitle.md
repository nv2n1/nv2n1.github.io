---
title: "SDL_GetWindowTitle(3)"
name: "sdl_getwindowtitle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowtitle/"
description: "SDL_GetWindowTitle – Get the title of a window."
---

<p>SDL_GetWindowTitle – Get the title of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
const char * SDL_GetWindowTitle(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the title of the window in UTF-8 format or &quot;&quot; if there is no title.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowTitle</b>(3)</p>
