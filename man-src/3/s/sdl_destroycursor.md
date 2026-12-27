---
title: "SDL_DestroyCursor(3)"
name: "sdl_destroycursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroycursor/"
description: "SDL_DestroyCursor – Free a previously-created cursor."
---

<p>SDL_DestroyCursor – Free a previously-created cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
void SDL_DestroyCursor(SDL_Cursor *cursor);</code></pre><h2>DESCRIPTION</h2>
<p>Use this function to free cursor resources created with <b>SDL_CreateCursor</b>(), <b>SDL_CreateColorCursor</b>() or <b>SDL_CreateSystemCursor</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>cursor</i></dt> 
<dd>the cursor to free.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateAnimatedCursor</b>(3), <b>SDL_CreateColorCursor</b>(3), <b><a href="/docs/linux/man/3-sdl_createcursor/">SDL_CreateCursor</a></b>(3), <b>SDL_CreateSystemCursor</b>(3)</p>
