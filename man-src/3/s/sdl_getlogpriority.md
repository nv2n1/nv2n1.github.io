---
title: "SDL_GetLogPriority(3)"
name: "sdl_getlogpriority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getlogpriority/"
description: "SDL_GetLogPriority – Get the priority of a particular log category."
---

<p>SDL_GetLogPriority – Get the priority of a particular log category.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
SDL_LogPriority SDL_GetLogPriority(int category);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>category</i></dt> 
<dd>the category to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_LogPriority</b> for the requested category.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetLogPriority</b>(3)</p>
