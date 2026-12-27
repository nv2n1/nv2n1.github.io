---
title: "SDL_SetLogPriorityPrefix(3)"
name: "sdl_setlogpriorityprefix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setlogpriorityprefix/"
description: "SDL_SetLogPriorityPrefix – Set the text prepended to log messages of a given priority."
---

<p>SDL_SetLogPriorityPrefix – Set the text prepended to log messages of a given priority.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
bool SDL_SetLogPriorityPrefix(SDL_LogPriority priority, const char *prefix);</code></pre><h2>DESCRIPTION</h2>
<p>By default <b>SDL_LOG_PRIORITY_INFO</b> and below have no prefix, and <b>SDL_LOG_PRIORITY_WARN</b> and higher have a prefix showing their priority, e.g. &quot;WARNING: &quot;.</p>
<p>This function makes a copy of its string argument, <b>prefix</b>, so it is not necessary to keep the value of <b>prefix</b> alive after the call returns.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>priority</i></dt> 
<dd>the <b>SDL_LogPriority</b> to modify.</dd> 
<dt><i>prefix</i></dt> 
<dd>the prefix to use for that log priority, or NULL to use no prefix.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetLogPriorities</b>(3), <b>SDL_SetLogPriority</b>(3)</p>
