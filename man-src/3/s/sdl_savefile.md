---
title: "SDL_SaveFile(3)"
name: "sdl_savefile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_savefile/"
description: "SDL_SaveFile – Save all the data into a file path."
---

<p>SDL_SaveFile – Save all the data into a file path.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_SaveFile(const char *file, const void *data, size_t datasize);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>the path to write all available data into.</dd> 
<dt><i>data</i></dt> 
<dd>the data to be written. If datasize is 0, may be NULL or a invalid pointer.</dd> 
<dt><i>datasize</i></dt> 
<dd>the number of bytes to be written.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SaveFile_IO</b>(3), <b>SDL_LoadFile</b>(3)</p>
