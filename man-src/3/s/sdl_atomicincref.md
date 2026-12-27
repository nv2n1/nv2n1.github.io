---
title: "SDL_AtomicIncRef(3)"
name: "sdl_atomicincref"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_atomicincref/"
description: "SDL_AtomicIncRef – Increment an atomic variable used as a reference count."
---

<p>SDL_AtomicIncRef – Increment an atomic variable used as a reference count.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
#define SDL_AtomicIncRef(a)    SDL_AddAtomicInt(a, 1)</code></pre><h2>DESCRIPTION</h2>
<p><b>Note: If you don't know what this macro is for, you shouldn't use it!</b></p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to an <b>SDL_AtomicInt</b> to increment.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the previous value of the atomic variable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AtomicDecRef</b>(3)</p>
