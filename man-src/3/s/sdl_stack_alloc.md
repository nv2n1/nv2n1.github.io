---
title: "SDL_stack_alloc(3)"
name: "sdl_stack_alloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stack_alloc/"
description: "SDL_stack_alloc – Allocate memory on the stack (maybe)."
---

<p>SDL_stack_alloc – Allocate memory on the stack (maybe).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_stack_alloc(type, count)    (type*)alloca(sizeof(type)*(count))</code></pre><h2>DESCRIPTION</h2>
<p>If SDL knows how to access alloca() on the current platform, it will use it to stack-allocate memory here. If it doesn't, it will use <b>SDL_malloc</b>() to heap-allocate memory.</p>
<p>Since this might not be stack memory at all, it's important that you check the returned pointer for NULL, and that you call <b>SDL_stack_free</b> on the memory when done with it. Since this might be stack memory, it's important that you don't allocate large amounts of it, or allocate in a loop without returning from the function, so the stack doesn't overflow.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the datatype of the memory to allocate.</dd> 
<dt><i>count</i></dt> 
<dd>the number of <b>type</b> objects to allocate.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns newly-allocated memory, or NULL on failure.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_stack_free</b>(3)</p>
