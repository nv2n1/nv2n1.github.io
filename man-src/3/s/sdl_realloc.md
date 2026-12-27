---
title: "SDL_realloc(3)"
name: "sdl_realloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_realloc/"
description: "SDL_realloc – Change the size of allocated memory."
---

<p>SDL_realloc – Change the size of allocated memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_realloc(void *mem, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The memory returned by this function must be freed with <b>SDL_free</b>().</p>
<p>If <b>size</b> is 0, it will be set to 1. Note that this is unlike some other C runtime <b>realloc</b> implementations, which may treat <b>realloc(mem, 0)</b> the same way as <b>free(mem)</b>.</p>
<p>If <b>mem</b> is NULL, the behavior of this function is equivalent to <b>SDL_malloc</b>(). Otherwise, the function can have one of three possible outcomes:</p>
<p>• If it returns the same pointer as <b>mem</b>, it means that <b>mem</b> was resized in place without freeing.</p>
<p>• If it returns a different non-NULL pointer, it means that <b>mem</b> was freed and cannot be dereferenced anymore.</p>
<p>• If it returns NULL (indicating failure), then <b>mem</b> will remain valid and must still be freed with <b>SDL_free</b>().</p>
<p>If the allocation is successfully resized, the returned pointer is guaranteed to be aligned to either the <i>fundamental alignment</i> <b></b>(<b>alignof(max_align_t)</b> in C11 and later) or <b>2</b> <i> sizeof(void </i>)&quot; , whichever is smaller.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mem</i></dt> 
<dd>a pointer to allocated memory to reallocate, or NULL.</dd> 
<dt><i>size</i></dt> 
<dd>the new size of the memory.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the newly allocated memory, or NULL if allocation failed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_free</b>(3), <b>SDL_malloc</b>(3), <b>SDL_calloc</b>(3)</p>
