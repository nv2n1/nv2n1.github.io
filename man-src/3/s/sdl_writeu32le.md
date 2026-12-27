---
title: "SDL_WriteU32LE(3)"
name: "sdl_writeu32le"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_writeu32le/"
description: "SDL_WriteU32LE – Use this function to write 32 bits in native format to an SDL_IOStream as little-endian data."
---

<p>SDL_WriteU32LE – Use this function to write 32 bits in native format to an <b>SDL_IOStream</b> as little-endian data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_WriteU32LE(SDL_IOStream *dst, Uint32 value);</code></pre><h2>DESCRIPTION</h2>
<p>SDL byteswaps the data only if necessary, so the application always specifies native format, and the data written will be in little-endian format.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>the stream to which data will be written.</dd> 
<dt><i>value</i></dt> 
<dd>the data to be written, in native format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on successful write or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
