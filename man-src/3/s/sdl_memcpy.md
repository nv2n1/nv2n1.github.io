---
title: "SDL_memcpy(3)"
name: "sdl_memcpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memcpy/"
description: "SDL_memcpy – Copy non-overlapping memory."
---

<p>SDL_memcpy – Copy non-overlapping memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_memcpy(void *dst, const void *src, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>The memory regions must not overlap. If they do, use <b>SDL_memmove</b>() instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>The destination memory region. Must not be NULL, and must not overlap with <b>src</b>.  </dd> 
<dt><i>src</i></dt> 
<dd>The source memory region. Must not be NULL, and must not overlap with <b>dst</b>.  </dd> 
<dt><i>len</i></dt> 
<dd>The length in bytes of both <b>dst</b> and <b>src</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>dst</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_memmove</b>(3)</p>
