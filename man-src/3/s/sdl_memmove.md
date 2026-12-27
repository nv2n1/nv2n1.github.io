---
title: "SDL_memmove(3)"
name: "sdl_memmove"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memmove/"
description: "SDL_memmove – Copy memory ranges that might overlap."
---

<p>SDL_memmove – Copy memory ranges that might overlap.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_memmove(void *dst, const void *src, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>It is okay for the memory regions to overlap. If you are confident that the regions never overlap, using <b>SDL_memcpy</b>() may improve performance.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>The destination memory region. Must not be NULL.</dd> 
<dt><i>src</i></dt> 
<dd>The source memory region. Must not be NULL.</dd> 
<dt><i>len</i></dt> 
<dd>The length in bytes of both <b>dst</b> and <b>src</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>dst</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_memcpy</b>(3)</p>
