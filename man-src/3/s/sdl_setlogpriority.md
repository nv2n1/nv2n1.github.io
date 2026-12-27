---
title: "SDL_SetLogPriority(3)"
name: "sdl_setlogpriority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setlogpriority/"
description: "SDL_SetLogPriority – Set the priority of a particular log category."
---

<p>SDL_SetLogPriority – Set the priority of a particular log category.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
void SDL_SetLogPriority(int category, SDL_LogPriority priority);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>category</i></dt> 
<dd>the category to assign a priority to.</dd> 
<dt><i>priority</i></dt> 
<dd>the <b>SDL_LogPriority</b> to assign.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetLogPriority</b>(3), <b>SDL_ResetLogPriorities</b>(3), <b>SDL_SetLogPriorities</b>(3)</p>
