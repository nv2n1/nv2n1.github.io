---
title: "SDL_LoadObject(3)"
name: "sdl_loadobject"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadobject/"
description: "SDL_LoadObject – Dynamically load a shared object."
---

<p>SDL_LoadObject – Dynamically load a shared object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_loadso.h&gt;
SDL_SharedObject * SDL_LoadObject(const char *sofile);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sofile</i></dt> 
<dd>a system-dependent name of the object file.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an opaque pointer to the object handle or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LoadFunction</b>(3), <b>SDL_UnloadObject</b>(3)</p>
