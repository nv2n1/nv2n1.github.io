---
title: "SDL_HideCursor(3)"
name: "sdl_hidecursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hidecursor/"
description: "SDL_HideCursor – Hide the cursor."
---

<p>SDL_HideCursor – Hide the cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_HideCursor(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CursorVisible</b>(3), <b><a href="/docs/linux/man/3-sdl_showcursor/">SDL_ShowCursor</a></b>(3)</p>
