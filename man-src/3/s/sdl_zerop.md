---
title: "SDL_zerop(3)"
name: "sdl_zerop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_zerop/"
description: "SDL_zerop – Clear an object's memory to zero, using a pointer."
---

<p>SDL_zerop – Clear an object's memory to zero, using a pointer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_zerop(x) SDL_memset((x), 0, sizeof(*(x)))</code></pre><h2>DESCRIPTION</h2>
<p>This is wrapper over <b>SDL_memset</b> that handles calculating the object size, so there's no chance of copy/paste errors, and the code is cleaner.</p>
<p>This requires a pointer to an object, not an object itself, nor an array.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>a pointer to the object to clear.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_zero</b>(3), <b>SDL_zeroa</b>(3)</p>
