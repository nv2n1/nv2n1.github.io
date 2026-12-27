---
title: "SDL_memset4(3)"
name: "sdl_memset4"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memset4/"
description: "SDL_memset4 – Initialize all 32-bit words of buffer of memory to a specific value."
---

<p>SDL_memset4 – Initialize all 32-bit words of buffer of memory to a specific value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_memset4(void *dst, Uint32 val, size_t dwords);</code></pre><h2>DESCRIPTION</h2>
<p>This function will set a buffer of <b>dwords</b> <b>Uint32</b> values, pointed to by <b>dst</b>, to the value specified in <b>val</b>.</p>
<p>Unlike <b>SDL_memset</b>, this sets 32-bit values, not bytes, so it's not limited to a range of 0-255.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>the destination memory region. Must not be NULL.</dd> 
<dt><i>val</i></dt> 
<dd>the <b>Uint32</b> value to set.</dd> 
<dt><i>dwords</i></dt> 
<dd>the number of <b>Uint32</b> values to set in <b>dst</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>dst</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
