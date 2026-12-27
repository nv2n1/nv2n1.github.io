---
title: "SDL_CloseIO(3)"
name: "sdl_closeio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closeio/"
description: "SDL_CloseIO – Close and free an allocated SDL_IOStream structure."
---

<p>SDL_CloseIO – Close and free an allocated <b>SDL_IOStream</b> structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_CloseIO(SDL_IOStream *context);</code></pre><h2>DESCRIPTION</h2>
<p><b>SDL_CloseIO</b>() closes and cleans up the <b>SDL_IOStream</b> stream. It releases any resources used by the stream and frees the <b>SDL_IOStream</b> itself. This returns true on success, or false if the stream failed to flush to its output (e.g. to disk).</p>
<p>Note that if this fails to flush the stream for any reason, this function reports an error, but the <b>SDL_IOStream</b> is still invalid once this function returns.</p>
<p>This call flushes any buffered writes to the operating system, but there are no guarantees that those writes have gone to physical media; they might be in the OS's file cache, waiting to go to disk later. If it's absolutely crucial that writes go to disk immediately, so they are definitely stored even if the power fails before the file cache would have caught up, one should call <b>SDL_FlushIO</b>() before closing. Note that flushing takes time and makes the system and your app operate less efficiently, so do so sparingly.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd> <p><b>SDL_IOStream</b> structure to close.</p> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenIO</b>(3)</p>
