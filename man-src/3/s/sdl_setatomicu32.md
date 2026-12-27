---
title: "SDL_SetAtomicU32(3)"
name: "sdl_setatomicu32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setatomicu32/"
description: "SDL_SetAtomicU32 – Set an atomic variable to a value."
---

<p>SDL_SetAtomicU32 – Set an atomic variable to a value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
Uint32 SDL_SetAtomicU32(SDL_AtomicU32 *a, Uint32 v);</code></pre><h2>DESCRIPTION</h2>
<p>This function also acts as a full memory barrier.</p>
<p><b>Note: If you don't know what this function is for, you shouldn't use it!</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to an <b>SDL_AtomicU32</b> variable to be modified.</dd> 
<dt><i>v</i></dt> 
<dd>the desired value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the previous value of the atomic variable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAtomicU32</b>(3)</p>
