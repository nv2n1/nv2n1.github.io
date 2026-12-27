---
title: "SDL_IOFromDynamicMem(3)"
name: "sdl_iofromdynamicmem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iofromdynamicmem/"
description: "SDL_IOFromDynamicMem – Use this function to create an SDL_IOStream that is backed by dynamically allocated memory."
---

<p>SDL_IOFromDynamicMem – Use this function to create an <b>SDL_IOStream</b> that is backed by dynamically allocated memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
SDL_IOStream * SDL_IOFromDynamicMem(void);</code></pre><h2>DESCRIPTION</h2>
<p>This supports the following properties to provide access to the memory and control over allocations:</p>
<p>• <b>SDL_PROP_IOSTREAM_DYNAMIC_MEMORY_POINTER</b>: a pointer to the internal memory of the stream. This can be set to NULL to transfer ownership of the memory to the application, which should free the memory with <b>SDL_free</b>(). If this is done, the next operation on the stream must be <b>SDL_CloseIO</b>().</p>
<p>• <b>SDL_PROP_IOSTREAM_DYNAMIC_CHUNKSIZE_NUMBER</b>: memory will be allocated in multiples of this size, defaulting to 1024.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a pointer to a new <b>SDL_IOStream</b> structure or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseIO</b>(3), <b>SDL_ReadIO</b>(3), <b>SDL_SeekIO</b>(3), <b>SDL_TellIO</b>(3), <b>SDL_WriteIO</b>(3)</p>
