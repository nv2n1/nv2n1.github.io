---
title: "SDL_GetAtomicPointer(3)"
name: "sdl_getatomicpointer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getatomicpointer/"
description: "SDL_GetAtomicPointer – Get the value of a pointer atomically."
---

<p>SDL_GetAtomicPointer – Get the value of a pointer atomically.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
void * SDL_GetAtomicPointer(void **a);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note: If you don't know what this function is for, you shouldn't use it!</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to a pointer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current value of a pointer.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CompareAndSwapAtomicPointer</b>(3), <b>SDL_SetAtomicPointer</b>(3)</p>
