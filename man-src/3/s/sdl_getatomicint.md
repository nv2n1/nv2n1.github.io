---
title: "SDL_GetAtomicInt(3)"
name: "sdl_getatomicint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getatomicint/"
description: "SDL_GetAtomicInt – Get the value of an atomic variable."
---

<p>SDL_GetAtomicInt – Get the value of an atomic variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
int SDL_GetAtomicInt(SDL_AtomicInt *a);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note: If you don't know what this function is for, you shouldn't use it!</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to an <b>SDL_AtomicInt</b> variable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current value of an atomic variable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAtomicInt</b>(3)</p>
