---
title: "SDL_memset(3)"
name: "sdl_memset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memset/"
description: "SDL_memset – Initialize all bytes of buffer of memory to a specific value."
---

<p>SDL_memset – Initialize all bytes of buffer of memory to a specific value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void * SDL_memset(void *dst, int c, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>This function will set <b>len</b> bytes, pointed to by <b>dst</b>, to the value specified in <b>c</b>.</p>
<p>Despite <b>c</b> being an <b>int</b> instead of a <b>char</b>, this only operates on bytes; <b>c</b> must be a value between 0 and 255, inclusive.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>the destination memory region. Must not be NULL.</dd> 
<dt><i>c</i></dt> 
<dd>the byte value to set.</dd> 
<dt><i>len</i></dt> 
<dd>the length, in bytes, to set in <b>dst</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>dst</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
