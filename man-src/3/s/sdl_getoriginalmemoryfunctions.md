---
title: "SDL_GetOriginalMemoryFunctions(3)"
name: "sdl_getoriginalmemoryfunctions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getoriginalmemoryfunctions/"
description: "SDL_GetOriginalMemoryFunctions – Get the original set of SDL memory functions."
---

<p>SDL_GetOriginalMemoryFunctions – Get the original set of SDL memory functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void SDL_GetOriginalMemoryFunctions(SDL_malloc_func *malloc_func,
                                SDL_calloc_func *calloc_func,
                                SDL_realloc_func *realloc_func,
                                SDL_free_func *free_func);</code></pre><h2>DESCRIPTION</h2>
<p>This is what <b>SDL_malloc</b> and friends will use by default, if there has been no call to <b>SDL_SetMemoryFunctions</b>. This is not necessarily using the C runtime's <b>malloc</b> functions behind the scenes! Different platforms and build configurations might do any number of unexpected things.</p>
 <h2>FUNCTION PARAMETERS</h2>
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
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
