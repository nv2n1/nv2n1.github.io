---
title: "SDL_ReadS64LE(3)"
name: "sdl_reads64le"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_reads64le/"
description: "SDL_ReadS64LE – Use this function to read 64 bits of little-endian data from an SDL_IOStream and return in native format."
---

<p>SDL_ReadS64LE – Use this function to read 64 bits of little-endian data from an <b>SDL_IOStream</b> and return in native format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_ReadS64LE(SDL_IOStream *src, Sint64 *value);</code></pre><h2>DESCRIPTION</h2>
<p>SDL byteswaps the data only if necessary, so the data returned will be in the native byte order.</p>
<p>This function will return false when the data stream is completely read, and <b>SDL_GetIOStatus</b>() will return <b>SDL_IO_STATUS_EOF</b>. If false is returned and the stream is not at EOF, <b>SDL_GetIOStatus</b>() will return a different error value and <b>SDL_GetError</b>() will offer a human-readable message.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the stream from which to read data.</dd> 
<dt><i>value</i></dt> 
<dd>a pointer filled in with the data read.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on successful read or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
