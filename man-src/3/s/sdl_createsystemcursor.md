---
title: "SDL_CreateSystemCursor(3)"
name: "sdl_createsystemcursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createsystemcursor/"
description: "SDL_CreateSystemCursor – Create a system cursor."
---

<p>SDL_CreateSystemCursor – Create a system cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_Cursor * SDL_CreateSystemCursor(SDL_SystemCursor id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>an <b>SDL_SystemCursor</b> enum value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a cursor on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyCursor</b>(3)</p>
