---
title: "SDL_GetDefaultLogOutputFunction(3)"
name: "sdl_getdefaultlogoutputfunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdefaultlogoutputfunction/"
description: "SDL_GetDefaultLogOutputFunction – Get the default log output function."
---

<p>SDL_GetDefaultLogOutputFunction – Get the default log output function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
SDL_LogOutputFunction SDL_GetDefaultLogOutputFunction(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the default log output callback. It should be called with NULL for the userdata argument.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetLogOutputFunction</b>(3), <b>SDL_GetLogOutputFunction</b>(3)</p>
