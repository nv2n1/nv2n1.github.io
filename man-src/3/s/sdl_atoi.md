---
title: "SDL_atoi(3)"
name: "sdl_atoi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_atoi/"
description: "SDL_atoi – Parse an int from a string."
---

<p>SDL_atoi – Parse an <b>int</b> from a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_atoi(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>The result of calling <b>SDL_atoi(str)</b> is equivalent to <b>(int)SDL_strtol(str, NULL, 10)</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>The null-terminated string to read. Must not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the parsed <b>int</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_atof</b>(3), <b>SDL_strtol</b>(3), <b>SDL_strtoul</b>(3), <b>SDL_strtoll</b>(3), <b>SDL_strtoull</b>(3), <b>SDL_strtod</b>(3), <b>SDL_itoa</b>(3)</p>
