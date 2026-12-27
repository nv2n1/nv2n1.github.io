---
title: "SDL_aligned_alloc(3)"
name: "sdl_aligned_alloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_aligned_alloc/"
description: "SDL_aligned_alloc – Allocate memory aligned to a specific alignment."
---

<p>SDL_aligned_alloc – Allocate memory aligned to a specific alignment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_aligned_alloc(size_t alignment, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The memory returned by this function must be freed with <b>SDL_aligned_free</b>(), _not_ <b>SDL_free</b>().</p>
<p>If <b>alignment</b> is less than the size of <b>void *</b>, it will be increased to match that.</p>
<p>The returned memory address will be a multiple of the alignment value, and the size of the memory allocated will be a multiple of the alignment value.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>alignment</i></dt> 
<dd>the alignment of the memory.</dd> 
<dt><i>size</i></dt> 
<dd>the size to allocate.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the aligned memory, or NULL if allocation failed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_aligned_free</b>(3)</p>
