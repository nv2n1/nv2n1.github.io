---
title: "SDL_ClearError(3)"
name: "sdl_clearerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clearerror/"
description: "SDL_ClearError – Clear any previous error message for this thread."
---

<p>SDL_ClearError – Clear any previous error message for this thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_error.h&gt;
bool SDL_ClearError(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_geterror/">SDL_GetError</a></b>(3), <b>SDL_SetError</b>(3)</p>
