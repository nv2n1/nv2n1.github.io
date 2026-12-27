---
title: "SDL_SetAtomicPointer(3)"
name: "sdl_setatomicpointer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setatomicpointer/"
description: "SDL_SetAtomicPointer – Set a pointer to a value atomically."
---

<p>SDL_SetAtomicPointer – Set a pointer to a value atomically.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
void * SDL_SetAtomicPointer(void **a, void *v);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note: If you don't know what this function is for, you shouldn't use it!</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to a pointer.</dd> 
<dt><i>v</i></dt> 
<dd>the desired pointer value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the previous value of the pointer.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CompareAndSwapAtomicPointer</b>(3), <b>SDL_GetAtomicPointer</b>(3)</p>
