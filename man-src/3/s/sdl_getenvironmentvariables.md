---
title: "SDL_GetEnvironmentVariables(3)"
name: "sdl_getenvironmentvariables"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getenvironmentvariables/"
description: "SDL_GetEnvironmentVariables – Get all variables in the environment."
---

<p>SDL_GetEnvironmentVariables – Get all variables in the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char ** SDL_GetEnvironmentVariables(SDL_Environment *env);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>env</i></dt> 
<dd>the environment to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of pointers to environment variables in the form &quot;variable=value&quot; or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetEnvironment</b>(3), <b>SDL_CreateEnvironment</b>(3), <b>SDL_GetEnvironmentVariables</b>(3), <b>SDL_SetEnvironmentVariable</b>(3), <b>SDL_UnsetEnvironmentVariable</b>(3)</p>
