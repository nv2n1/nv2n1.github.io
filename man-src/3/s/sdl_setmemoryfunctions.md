---
title: "SDL_SetMemoryFunctions(3)"
name: "sdl_setmemoryfunctions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setmemoryfunctions/"
description: "SDL_SetMemoryFunctions – Replace SDL's memory allocation functions with a custom set."
---

<p>SDL_SetMemoryFunctions – Replace SDL's memory allocation functions with a custom set.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
bool SDL_SetMemoryFunctions(SDL_malloc_func malloc_func,
                                SDL_calloc_func calloc_func,
                                SDL_realloc_func realloc_func,
                                SDL_free_func free_func);</code></pre><h2>DESCRIPTION</h2>
<p>It is not safe to call this function once any allocations have been made, as future calls to <b>SDL_free</b> will use the new allocator, even if they came from an <b>SDL_malloc</b> made with the old one!</p>
<p>If used, usually this needs to be the first call made into the SDL library, if not the very first thing done at program startup time.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>malloc_func</i></dt> 
<dd>custom malloc function.</dd> 
<dt><i>calloc_func</i></dt> 
<dd>custom calloc function.</dd> 
<dt><i>realloc_func</i></dt> 
<dd>custom realloc function.</dd> 
<dt><i>free_func</i></dt> 
<dd>custom free function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but one should not replace the memory functions once any allocations are made!</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetMemoryFunctions</b>(3), <b>SDL_GetOriginalMemoryFunctions</b>(3)</p>
