---
title: "SDL_GetLogOutputFunction(3)"
name: "sdl_getlogoutputfunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getlogoutputfunction/"
description: "SDL_GetLogOutputFunction – Get the current log output function."
---

<p>SDL_GetLogOutputFunction – Get the current log output function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
void SDL_GetLogOutputFunction(SDL_LogOutputFunction *callback, void **userdata);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>an <b>SDL_LogOutputFunction</b> filled in with the current log callback.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer filled in with the pointer that is passed to <b>callback</b>.  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDefaultLogOutputFunction</b>(3), <b>SDL_SetLogOutputFunction</b>(3)</p>
