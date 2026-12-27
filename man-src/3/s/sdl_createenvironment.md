---
title: "SDL_CreateEnvironment(3)"
name: "sdl_createenvironment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createenvironment/"
description: "SDL_CreateEnvironment – Create a set of environment variables"
---

<p>SDL_CreateEnvironment – Create a set of environment variables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
SDL_Environment * SDL_CreateEnvironment(bool populated);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>populated</i></dt> 
<dd>true to initialize it from the C runtime environment, false to create an empty environment.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the new environment or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>If <b>populated</b> is false, it is safe to call this function from any thread, otherwise it is safe if no other threads are calling setenv() or unsetenv()</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetEnvironmentVariable</b>(3), <b>SDL_GetEnvironmentVariables</b>(3), <b>SDL_SetEnvironmentVariable</b>(3), <b>SDL_UnsetEnvironmentVariable</b>(3), <b>SDL_DestroyEnvironment</b>(3)</p>
