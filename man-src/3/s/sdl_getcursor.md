---
title: "sdl_getcursor(3)"
name: "sdl_getcursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcursor/"
description: "SDL_GetCursor – Get the active cursor."
---

<p>SDL_GetCursor – Get the active cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_Cursor * SDL_GetCursor(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a pointer to the current cursor which is owned by the library. It is not necessary to free the cursor with <b>SDL_DestroyCursor</b>().</p>
 <h2>RETURN VALUE</h2>
<p>Returns the active cursor or NULL if there is no mouse.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_setcursor/">SDL_SetCursor</a></b>(3)</p>
