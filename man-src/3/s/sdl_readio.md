---
title: "SDL_ReadIO(3)"
name: "sdl_readio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_readio/"
description: "SDL_ReadIO – Read from a data source."
---

<p>SDL_ReadIO – Read from a data source.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
size_t SDL_ReadIO(SDL_IOStream *context, void *ptr, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>This function reads up <b>size</b> bytes from the data source to the area pointed at by <b>ptr</b>. This function may read less bytes than requested.</p>
<p>This function will return zero when the data stream is completely read, and <b>SDL_GetIOStatus</b>() will return <b>SDL_IO_STATUS_EOF</b>. If zero is returned and the stream is not at EOF, <b>SDL_GetIOStatus</b>() will return a different error value and <b>SDL_GetError</b>() will offer a human-readable message.</p>
<p>A request for zero bytes on a valid stream will return zero immediately without accessing the stream, so the stream status (EOF, err, etc) will not change.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>a pointer to an <b>SDL_IOStream</b> structure.</dd> 
<dt><i>ptr</i></dt> 
<dd>a pointer to a buffer to read data into.</dd> 
<dt><i>size</i></dt> 
<dd>the number of bytes to read from the data source.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes read, or 0 on end of file or other failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WriteIO</b>(3), <b>SDL_GetIOStatus</b>(3)</p>
