---
title: "SDL_IOFromConstMem(3)"
name: "sdl_iofromconstmem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iofromconstmem/"
description: "SDL_IOFromConstMem – Use this function to prepare a read-only memory buffer for use with SDL_IOStream."
---

<p>SDL_IOFromConstMem – Use this function to prepare a read-only memory buffer for use with <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
SDL_IOStream * SDL_IOFromConstMem(const void *mem, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets up an <b>SDL_IOStream</b> struct based on a memory area of a certain size. It assumes the memory area is not writable.</p>
<p>Attempting to write to this <b>SDL_IOStream</b> stream will report an error without writing to the memory buffer.</p>
<p>This memory buffer is not copied by the <b>SDL_IOStream</b>; the pointer you provide must remain valid until you close the stream.</p>
<p>If you need to write to a memory buffer, you should use <b>SDL_IOFromMem</b>() with a writable buffer of memory instead.</p>
<p>The following properties will be set at creation time by SDL:</p>
<p>• <b>SDL_PROP_IOSTREAM_MEMORY_POINTER</b>: this will be the <b>mem</b> parameter that was passed to this function.</p>
<p>• <b>SDL_PROP_IOSTREAM_MEMORY_SIZE_NUMBER</b>: this will be the <b>size</b> parameter that was passed to this function.</p>
<p>Additionally, the following properties are recognized:</p>
<p>• <b>SDL_PROP_IOSTREAM_MEMORY_FREE_FUNC_POINTER</b>: if this property is set to a non-NULL value it will be interpreted as a function of <b>SDL_free_func</b> type and called with the passed <b>mem</b> pointer when closing the stream. By default it is unset, i.e., the memory will not be freed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mem</i></dt> 
<dd>a pointer to a read-only buffer to feed an <b>SDL_IOStream</b> stream.</dd> 
<dt><i>size</i></dt> 
<dd>the buffer size, in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a new <b>SDL_IOStream</b> structure or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_IOFromMem</b>(3), <b>SDL_CloseIO</b>(3), <b>SDL_ReadIO</b>(3), <b>SDL_SeekIO</b>(3), <b>SDL_TellIO</b>(3)</p>
