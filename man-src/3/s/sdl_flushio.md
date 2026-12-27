---
title: "SDL_FlushIO(3)"
name: "sdl_flushio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flushio/"
description: "SDL_FlushIO – Flush any buffered data in the stream."
---

<p>SDL_FlushIO – Flush any buffered data in the stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_FlushIO(SDL_IOStream *context);</code></pre><h2>DESCRIPTION</h2>
<p>This function makes sure that any buffered data is written to the stream. Normally this isn't necessary but if the stream is a pipe or socket it guarantees that any pending data is sent.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd> <p><b>SDL_IOStream</b> structure to flush.</p> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenIO</b>(3), <b>SDL_WriteIO</b>(3)</p>
