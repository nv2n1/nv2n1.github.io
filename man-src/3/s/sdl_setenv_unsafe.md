---
title: "SDL_setenv_unsafe(3)"
name: "sdl_setenv_unsafe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setenv_unsafe/"
description: "SDL_setenv_unsafe – Set the value of a variable in the environment."
---

<p>SDL_setenv_unsafe – Set the value of a variable in the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_setenv_unsafe(const char *name, const char *value, int overwrite);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the name of the variable to set.</dd> 
<dt><i>value</i></dt> 
<dd>the value of the variable to set.</dd> 
<dt><i>overwrite</i></dt> 
<dd>1 to overwrite the variable if it exists, 0 to return success without setting the variable if it already exists.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -1 on error.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe, consider using <b>SDL_SetEnvironmentVariable</b>() instead.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetEnvironmentVariable</b>(3)</p>
