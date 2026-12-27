---
title: "SDL_AddAtomicInt(3)"
name: "sdl_addatomicint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addatomicint/"
description: "SDL_AddAtomicInt – Add to an atomic variable."
---

<p>SDL_AddAtomicInt – Add to an atomic variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
int SDL_AddAtomicInt(SDL_AtomicInt *a, int v);</code></pre><h2>DESCRIPTION</h2>
<p>This function also acts as a full memory barrier.</p>
<p><b>Note: If you don't know what this function is for, you shouldn't use it!</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to an <b>SDL_AtomicInt</b> variable to be modified.</dd> 
<dt><i>v</i></dt> 
<dd>the desired value to add.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the previous value of the atomic variable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AtomicDecRef</b>(3), <b>SDL_AtomicIncRef</b>(3)</p>
