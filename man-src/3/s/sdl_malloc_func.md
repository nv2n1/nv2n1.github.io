---
title: "SDL_malloc_func(3)"
name: "sdl_malloc_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_malloc_func/"
description: "SDL_malloc_func – A callback used to implement SDL_malloc()."
---

<p>SDL_malloc_func – A callback used to implement <b>SDL_malloc</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
typedef void *(SDLCALL *SDL_malloc_func)(size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>SDL will always ensure that the passed <b>size</b> is greater than 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>size</i></dt> 
<dd>the size to allocate.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the allocated memory, or NULL if allocation failed.</p>
 <h2>THREAD SAFETY</h2>
<p>It should be safe to call this callback from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_malloc</b>(3), <b>SDL_GetOriginalMemoryFunctions</b>(3), <b>SDL_GetMemoryFunctions</b>(3), <b>SDL_SetMemoryFunctions</b>(3)</p>
