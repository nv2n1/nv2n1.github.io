---
title: "SDL_SaveFile_IO(3)"
name: "sdl_savefile_io"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_savefile_io/"
description: "SDL_SaveFile_IO – Save all the data into an SDL data stream."
---

<p>SDL_SaveFile_IO – Save all the data into an SDL data stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_SaveFile_IO(SDL_IOStream *src, const void *data, size_t datasize, bool closeio);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_IOStream</b> to write all data to.</dd> 
<dt><i>data</i></dt> 
<dd>the data to be written. If datasize is 0, may be NULL or a invalid pointer.</dd> 
<dt><i>datasize</i></dt> 
<dd>the number of bytes to be written.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, calls <b>SDL_CloseIO</b>() on <b>src</b> before returning, even in the case of an error.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SaveFile</b>(3), <b>SDL_LoadFile_IO</b>(3)</p>
