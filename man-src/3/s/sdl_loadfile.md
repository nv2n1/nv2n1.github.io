---
title: "SDL_LoadFile(3)"
name: "sdl_loadfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadfile/"
description: "SDL_LoadFile – Load all the data from a file path."
---

<p>SDL_LoadFile – Load all the data from a file path.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
void * SDL_LoadFile(const char *file, size_t *datasize);</code></pre><h2>DESCRIPTION</h2>
<p>The data is allocated with a zero byte at the end (null terminated) for convenience. This extra byte is not included in the value reported via <b>datasize</b>.</p>
<p>The data should be freed with <b>SDL_free</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>the path to read all available data from.</dd> 
<dt><i>datasize</i></dt> 
<dd>if not NULL, will store the number of bytes read.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the data or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LoadFile_IO</b>(3), <b>SDL_SaveFile</b>(3)</p>
