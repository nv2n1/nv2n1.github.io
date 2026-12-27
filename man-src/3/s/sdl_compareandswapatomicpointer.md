---
title: "SDL_CompareAndSwapAtomicPointer(3)"
name: "sdl_compareandswapatomicpointer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_compareandswapatomicpointer/"
description: "SDL_CompareAndSwapAtomicPointer – Set a pointer to a new value if it is currently an old value."
---

<p>SDL_CompareAndSwapAtomicPointer – Set a pointer to a new value if it is currently an old value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
bool SDL_CompareAndSwapAtomicPointer(void **a, void *oldval, void *newval);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note: If you don't know what this function is for, you shouldn't use it!</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to a pointer.</dd> 
<dt><i>oldval</i></dt> 
<dd>the old pointer value.</dd> 
<dt><i>newval</i></dt> 
<dd>the new pointer value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the pointer was set, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CompareAndSwapAtomicInt</b>(3), <b>SDL_GetAtomicPointer</b>(3), <b>SDL_SetAtomicPointer</b>(3)</p>
