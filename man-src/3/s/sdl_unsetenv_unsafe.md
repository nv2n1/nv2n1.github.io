---
title: "SDL_unsetenv_unsafe(3)"
name: "sdl_unsetenv_unsafe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unsetenv_unsafe/"
description: "SDL_unsetenv_unsafe – Clear a variable from the environment."
---

<p>SDL_unsetenv_unsafe – Clear a variable from the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_unsetenv_unsafe(const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the name of the variable to unset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -1 on error.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe, consider using <b>SDL_UnsetEnvironmentVariable</b>() instead.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UnsetEnvironmentVariable</b>(3)</p>
