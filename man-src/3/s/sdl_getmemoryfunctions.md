---
title: "SDL_GetMemoryFunctions(3)"
name: "sdl_getmemoryfunctions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmemoryfunctions/"
description: "SDL_GetMemoryFunctions – Get the current set of SDL memory functions."
---

<p>SDL_GetMemoryFunctions – Get the current set of SDL memory functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void SDL_GetMemoryFunctions(SDL_malloc_func *malloc_func,
                        SDL_calloc_func *calloc_func,
                        SDL_realloc_func *realloc_func,
                        SDL_free_func *free_func);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>malloc_func</i></dt> 
<dd>filled with malloc function.</dd> 
<dt><i>calloc_func</i></dt> 
<dd>filled with calloc function.</dd> 
<dt><i>realloc_func</i></dt> 
<dd>filled with realloc function.</dd> 
<dt><i>free_func</i></dt> 
<dd>filled with free function.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This does not hold a lock, so do not call this in the unlikely event of a background thread calling <b>SDL_SetMemoryFunctions</b> simultaneously.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetMemoryFunctions</b>(3), <b>SDL_GetOriginalMemoryFunctions</b>(3)</p>
