---
title: "SDL_GetEnvironmentVariable(3)"
name: "sdl_getenvironmentvariable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getenvironmentvariable/"
description: "SDL_GetEnvironmentVariable – Get the value of a variable in the environment."
---

<p>SDL_GetEnvironmentVariable – Get the value of a variable in the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
const char * SDL_GetEnvironmentVariable(SDL_Environment *env, const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>env</i></dt> 
<dd>the environment to query.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the variable to get.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the value of the variable or NULL if it can't be found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetEnvironment</b>(3), <b>SDL_CreateEnvironment</b>(3), <b>SDL_GetEnvironmentVariables</b>(3), <b>SDL_SetEnvironmentVariable</b>(3), <b>SDL_UnsetEnvironmentVariable</b>(3)</p>
