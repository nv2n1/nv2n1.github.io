---
title: "SDL_WriteU8(3)"
name: "sdl_writeu8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_writeu8/"
description: "SDL_WriteU8 – Use this function to write a byte to an SDL_IOStream."
---

<p>SDL_WriteU8 – Use this function to write a byte to an <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_WriteU8(SDL_IOStream *dst, Uint8 value);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>the <b>SDL_IOStream</b> to write to.</dd> 
<dt><i>value</i></dt> 
<dd>the byte value to write.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on successful write or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
