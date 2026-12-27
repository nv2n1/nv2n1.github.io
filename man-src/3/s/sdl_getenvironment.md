---
title: "SDL_GetEnvironment(3)"
name: "sdl_getenvironment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getenvironment/"
description: "SDL_GetEnvironment – Get the process environment."
---

<p>SDL_GetEnvironment – Get the process environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
SDL_Environment * SDL_GetEnvironment(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is initialized at application start and is not affected by setenv() and unsetenv() calls after that point. Use <b>SDL_SetEnvironmentVariable</b>() and <b>SDL_UnsetEnvironmentVariable</b>() if you want to modify this environment, or <b>SDL_setenv_unsafe</b>() or <b>SDL_unsetenv_unsafe</b>() if you want changes to persist in the C runtime environment after <b>SDL_Quit</b>().</p>
 <h2>RETURN VALUE</h2>
<p>Returns a pointer to the environment for the process or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetEnvironmentVariable</b>(3), <b>SDL_GetEnvironmentVariables</b>(3), <b>SDL_SetEnvironmentVariable</b>(3), <b>SDL_UnsetEnvironmentVariable</b>(3)</p>
