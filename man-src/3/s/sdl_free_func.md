---
title: "SDL_free_func(3)"
name: "sdl_free_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_free_func/"
description: "SDL_free_func – A callback used to implement SDL_free()."
---

<p>SDL_free_func – A callback used to implement <b>SDL_free</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
typedef void (SDLCALL *SDL_free_func)(void *mem);</code></pre><h2>DESCRIPTION</h2>
<p>SDL will always ensure that the passed <b>mem</b> is a non-NULL pointer.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mem</i></dt> 
<dd>a pointer to allocated memory.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It should be safe to call this callback from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_free</b>(3), <b>SDL_GetOriginalMemoryFunctions</b>(3), <b>SDL_GetMemoryFunctions</b>(3), <b>SDL_SetMemoryFunctions</b>(3)</p>
