---
title: "SDL_TellIO(3)"
name: "sdl_tellio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_tellio/"
description: "SDL_TellIO – Determine the current read/write offset in an SDL_IOStream data stream."
---

<p>SDL_TellIO – Determine the current read/write offset in an <b>SDL_IOStream</b> data stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
Sint64 SDL_TellIO(SDL_IOStream *context);</code></pre><h2>DESCRIPTION</h2>
<p><b>SDL_TellIO</b> is actually a wrapper function that calls the <b>SDL_IOStream</b>'s <b>seek</b> method, with an offset of 0 bytes from <b>SDL_IO_SEEK_CUR</b>, to simplify application development.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>an <b>SDL_IOStream</b> data stream object from which to get the current offset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current offset in the stream, or -1 if the information can not be determined.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SeekIO</b>(3)</p>
