---
title: "SDL_calloc(3)"
name: "sdl_calloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_calloc/"
description: "SDL_calloc – Allocate a zero-initialized array."
---

<p>SDL_calloc – Allocate a zero-initialized array.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_calloc(size_t nmemb, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The memory returned by this function must be freed with <b>SDL_free</b>().</p>
<p>If either of <b>nmemb</b> or <b>size</b> is 0, they will both be set to 1.</p>
<p>If the allocation is successful, the returned pointer is guaranteed to be aligned to either the <i>fundamental alignment</i> <b></b>(<b>alignof(max_align_t)</b> in C11 and later) or <b>2</b> <i> sizeof(void </i>)&quot; , whichever is smaller.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>nmemb</i></dt> 
<dd>the number of elements in the array.</dd> 
<dt><i>size</i></dt> 
<dd>the size of each element of the array.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the allocated array, or NULL if allocation failed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_free</b>(3), <b>SDL_malloc</b>(3), <b>SDL_realloc</b>(3)</p>
