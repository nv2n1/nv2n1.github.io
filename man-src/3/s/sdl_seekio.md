---
title: "SDL_SeekIO(3)"
name: "sdl_seekio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_seekio/"
description: "SDL_SeekIO – Seek within an SDL_IOStream data stream."
---

<p>SDL_SeekIO – Seek within an <b>SDL_IOStream</b> data stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
Sint64 SDL_SeekIO(SDL_IOStream *context, Sint64 offset, SDL_IOWhence whence);</code></pre><h2>DESCRIPTION</h2>
<p>This function seeks to byte <b>offset</b>, relative to <b>whence</b>.</p>
<p><b>whence</b> may be any of the following values:</p>
<p>• <b>SDL_IO_SEEK_SET</b>: seek from the beginning of data</p>
<p>• <b>SDL_IO_SEEK_CUR</b>: seek relative to current read point</p>
<p>• <b>SDL_IO_SEEK_END</b>: seek relative to the end of data</p>
<p>If this stream can not seek, it will return -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>a pointer to an <b>SDL_IOStream</b> structure.</dd> 
<dt><i>offset</i></dt> 
<dd>an offset in bytes, relative to <b>whence</b> location; can be negative.</dd> 
<dt><i>whence</i></dt> 
<dd>any of <b>SDL_IO_SEEK_SET</b>, <b>SDL_IO_SEEK_CUR</b>, <b>SDL_IO_SEEK_END</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the final offset in the data stream after the seek or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_TellIO</b>(3)</p>
