---
title: "SDL_free(3)"
name: "sdl_free"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_free/"
description: "SDL_free – Free allocated memory."
---

<p>SDL_free – Free allocated memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void SDL_free(void *mem);</code></pre><h2>DESCRIPTION</h2>
<p>The pointer is no longer valid after this call and cannot be dereferenced anymore.</p>
<p>If <b>mem</b> is NULL, this function does nothing.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mem</i></dt> 
<dd>a pointer to allocated memory, or NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_malloc</b>(3), <b>SDL_calloc</b>(3), <b>SDL_realloc</b>(3)</p>
