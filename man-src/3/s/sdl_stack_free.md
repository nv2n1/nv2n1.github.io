---
title: "SDL_stack_free(3)"
name: "sdl_stack_free"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stack_free/"
description: "SDL_stack_free – Free memory previously allocated with SDL_stack_alloc."
---

<p>SDL_stack_free – Free memory previously allocated with <b>SDL_stack_alloc</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_stack_free(data) ((void)(data))</code></pre><h2>DESCRIPTION</h2>
<p>If SDL used alloca() to allocate this memory, this macro does nothing (other than insert <b>((void)(data)</b> so the compiler sees an expression) and the allocated memory will be automatically released when the function that called <b>SDL_stack_alloc</b>() returns. If SDL used <b>SDL_malloc</b>(), it will <b>SDL_free</b> the memory immediately.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>the pointer, from <b>SDL_stack_alloc</b>(), to free.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_stack_alloc</b>(3)</p>
