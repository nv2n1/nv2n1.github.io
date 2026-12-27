---
title: "SDL_Unsupported(3)"
name: "sdl_unsupported"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unsupported/"
description: "SDL_Unsupported – A macro to standardize error reporting on unsupported operations."
---

<p>SDL_Unsupported – A macro to standardize error reporting on unsupported operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_error.h&gt;
#define SDL_Unsupported()               SDL_SetError("That operation is not supported")</code></pre><h2>DESCRIPTION</h2>
<p>This simply calls <b>SDL_SetError</b>() with a standardized error string, for convenience, consistency, and clarity.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
