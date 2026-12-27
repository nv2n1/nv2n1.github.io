---
title: "SDL_SetLogOutputFunction(3)"
name: "sdl_setlogoutputfunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setlogoutputfunction/"
description: "SDL_SetLogOutputFunction – Replace the default log output function with one of your own."
---

<p>SDL_SetLogOutputFunction – Replace the default log output function with one of your own.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
void SDL_SetLogOutputFunction(SDL_LogOutputFunction callback, void *userdata);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>an <b>SDL_LogOutputFunction</b> to call instead of the default.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>callback</b>.  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDefaultLogOutputFunction</b>(3), <b>SDL_GetLogOutputFunction</b>(3)</p>
