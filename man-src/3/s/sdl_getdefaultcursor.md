---
title: "SDL_GetDefaultCursor(3)"
name: "sdl_getdefaultcursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdefaultcursor/"
description: "SDL_GetDefaultCursor – Get the default cursor."
---

<p>SDL_GetDefaultCursor – Get the default cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_Cursor * SDL_GetDefaultCursor(void);</code></pre><h2>DESCRIPTION</h2>
<p>You do not have to call <b>SDL_DestroyCursor</b>() on the return value, but it is safe to do so.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the default cursor on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
