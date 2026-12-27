---
title: "SDL_UnsetEnvironmentVariable(3)"
name: "sdl_unsetenvironmentvariable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unsetenvironmentvariable/"
description: "SDL_UnsetEnvironmentVariable – Clear a variable from the environment."
---

<p>SDL_UnsetEnvironmentVariable – Clear a variable from the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
bool SDL_UnsetEnvironmentVariable(SDL_Environment *env, const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>env</i></dt> 
<dd>the environment to modify.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the variable to unset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetEnvironment</b>(3), <b>SDL_CreateEnvironment</b>(3), <b>SDL_GetEnvironmentVariable</b>(3), <b>SDL_GetEnvironmentVariables</b>(3), <b>SDL_SetEnvironmentVariable</b>(3), <b>SDL_UnsetEnvironmentVariable</b>(3)</p>
