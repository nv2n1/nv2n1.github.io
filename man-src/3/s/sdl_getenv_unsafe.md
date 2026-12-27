---
title: "SDL_getenv_unsafe(3)"
name: "sdl_getenv_unsafe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getenv_unsafe/"
description: "SDL_getenv_unsafe – Get the value of a variable in the environment."
---

<p>SDL_getenv_unsafe – Get the value of a variable in the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
const char * SDL_getenv_unsafe(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This function bypasses SDL's cached copy of the environment and is not thread-safe.</p>
<p>On some platforms, this may make case-insensitive matches, while other platforms are case-sensitive. It is best to be precise with strings used for queries through this interface. <b>SDL_getenv</b> is always case-sensitive, however.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the name of the variable to get.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the value of the variable or NULL if it can't be found.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe, consider using <b>SDL_getenv</b>() instead.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_getenv</b>(3)</p>
