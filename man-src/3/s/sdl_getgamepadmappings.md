---
title: "SDL_GetGamepadMappings(3)"
name: "sdl_getgamepadmappings"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadmappings/"
description: "SDL_GetGamepadMappings – Get the current gamepad mappings."
---

<p>SDL_GetGamepadMappings – Get the current gamepad mappings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
char ** SDL_GetGamepadMappings(int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of mappings returned, can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an array of the mapping strings, NULL-terminated, or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
