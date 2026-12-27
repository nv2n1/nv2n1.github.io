---
title: "SDL_calloc_func(3)"
name: "sdl_calloc_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_calloc_func/"
description: "SDL_calloc_func – A callback used to implement SDL_calloc()."
---

<p>SDL_calloc_func – A callback used to implement <b>SDL_calloc</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
typedef void *(SDLCALL *SDL_calloc_func)(size_t nmemb, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>SDL will always ensure that the passed <b>nmemb</b> and <b>size</b> are both greater than 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>nmemb</i></dt> 
<dd>the number of elements in the array.</dd> 
<dt><i>size</i></dt> 
<dd>the size of each element of the array.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the allocated array, or NULL if allocation failed.</p>
 <h2>THREAD SAFETY</h2>
<p>It should be safe to call this callback from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_calloc</b>(3), <b>SDL_GetOriginalMemoryFunctions</b>(3), <b>SDL_GetMemoryFunctions</b>(3), <b>SDL_SetMemoryFunctions</b>(3)</p>
