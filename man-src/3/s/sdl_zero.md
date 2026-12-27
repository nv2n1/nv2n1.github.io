---
title: "SDL_zero(3)"
name: "sdl_zero"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_zero/"
description: "SDL_zero – Clear an object's memory to zero."
---

<p>SDL_zero – Clear an object's memory to zero.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_zero(x) SDL_memset(&amp;(x), 0, sizeof((x)))</code></pre><h2>DESCRIPTION</h2>
<p>This is wrapper over <b>SDL_memset</b> that handles calculating the object size, so there's no chance of copy/paste errors, and the code is cleaner.</p>
<p>This requires an object, not a pointer to an object, nor an array.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the object to clear.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_zerop</b>(3), <b>SDL_zeroa</b>(3)</p>
