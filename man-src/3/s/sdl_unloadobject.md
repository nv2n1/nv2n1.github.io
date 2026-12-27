---
title: "SDL_UnloadObject(3)"
name: "sdl_unloadobject"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unloadobject/"
description: "SDL_UnloadObject – Unload a shared object from memory."
---

<p>SDL_UnloadObject – Unload a shared object from memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_loadso.h&gt;
void SDL_UnloadObject(SDL_SharedObject *handle);</code></pre><h2>DESCRIPTION</h2>
<p>Note that any pointers from this object looked up through <b>SDL_LoadFunction</b>() will no longer be valid.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>handle</i></dt> 
<dd>a valid shared object handle returned by <b>SDL_LoadObject</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LoadObject</b>(3)</p>
