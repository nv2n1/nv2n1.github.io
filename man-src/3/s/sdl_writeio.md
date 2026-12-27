---
title: "SDL_WriteIO(3)"
name: "sdl_writeio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_writeio/"
description: "SDL_WriteIO – Write to an SDL_IOStream data stream."
---

<p>SDL_WriteIO – Write to an <b>SDL_IOStream</b> data stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
size_t SDL_WriteIO(SDL_IOStream *context, const void *ptr, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>This function writes exactly <b>size</b> bytes from the area pointed at by <b>ptr</b> to the stream. If this fails for any reason, it'll return less than <b>size</b> to demonstrate how far the write progressed. On success, it returns <b>size</b>.</p>
<p>On error, this function still attempts to write as much as possible, so it might return a positive value less than the requested write size.</p>
<p>The caller can use <b>SDL_GetIOStatus</b>() to determine if the problem is recoverable, such as a non-blocking write that can simply be retried later, or a fatal error.</p>
<p>A request for zero bytes on a valid stream will return zero immediately without accessing the stream, so the stream status (EOF, err, etc) will not change.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>a pointer to an <b>SDL_IOStream</b> structure.</dd> 
<dt><i>ptr</i></dt> 
<dd>a pointer to a buffer containing data to write.</dd> 
<dt><i>size</i></dt> 
<dd>the number of bytes to write.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes written, which will be less than <b>size</b> on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_IOprintf</b>(3), <b>SDL_ReadIO</b>(3), <b>SDL_SeekIO</b>(3), <b>SDL_FlushIO</b>(3), <b>SDL_GetIOStatus</b>(3)</p>
