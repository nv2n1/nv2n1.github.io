---
title: "SDL_getenv(3)"
name: "sdl_getenv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getenv/"
description: "SDL_getenv – Get the value of a variable in the environment."
---

<p>SDL_getenv – Get the value of a variable in the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
const char * SDL_getenv(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The name of the variable is case sensitive on all platforms.</p>
<p>This function uses SDL's cached copy of the environment and is thread-safe.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>the name of the variable to get.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the value of the variable or NULL if it can't be found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
