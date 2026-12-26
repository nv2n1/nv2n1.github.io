---
title: "sdl_setcursor(3)"
name: "sdl_setcursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setcursor/"
description: "SDL_SetCursor – Set the active cursor."
---

<p>SDL_SetCursor – Set the active cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_SetCursor(SDL_Cursor *cursor);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets the currently active cursor to the specified one. If the cursor is currently visible, the change will be immediately represented on the display. <b>SDL_SetCursor</b>(NULL) can be used to force cursor redraw, if this is desired for any reason.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>cursor</i></dt> 
<dd>a cursor to make active.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_getcursor/">SDL_GetCursor</a></b>(3)</p>
