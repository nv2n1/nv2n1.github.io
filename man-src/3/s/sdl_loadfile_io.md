---
title: "SDL_LoadFile_IO(3)"
name: "sdl_loadfile_io"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadfile_io/"
description: "SDL_LoadFile_IO – Load all the data from an SDL data stream."
---

<p>SDL_LoadFile_IO – Load all the data from an SDL data stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
void * SDL_LoadFile_IO(SDL_IOStream *src, size_t *datasize, bool closeio);</code></pre><h2>DESCRIPTION</h2>
<p>The data is allocated with a zero byte at the end (null terminated) for convenience. This extra byte is not included in the value reported via <b>datasize</b>.</p>
<p>The data should be freed with <b>SDL_free</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_IOStream</b> to read all available data from.</dd> 
<dt><i>datasize</i></dt> 
<dd>a pointer filled in with the number of bytes read, may be NULL.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, calls <b>SDL_CloseIO</b>() on <b>src</b> before returning, even in the case of an error.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the data or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LoadFile</b>(3), <b>SDL_SaveFile_IO</b>(3)</p>
