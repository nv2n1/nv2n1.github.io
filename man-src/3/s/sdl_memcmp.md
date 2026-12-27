---
title: "SDL_memcmp(3)"
name: "sdl_memcmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memcmp/"
description: "SDL_memcmp – Compare two buffers of memory."
---

<p>SDL_memcmp – Compare two buffers of memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_memcmp(const void *s1, const void *s2, size_t len);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>s1</i></dt> 
<dd>the first buffer to compare. NULL is not permitted!</dd> 
<dt><i>s2</i></dt> 
<dd>the second buffer to compare. NULL is not permitted!</dd> 
<dt><i>len</i></dt> 
<dd>the number of bytes to compare between the buffers.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than zero if s1 is &quot;less than&quot; s2, greater than zero if s1 is &quot;greater than&quot; s2, and zero if the buffers match exactly for <b>len</b> bytes.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
