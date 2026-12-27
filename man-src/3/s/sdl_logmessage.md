---
title: "SDL_LogMessage(3)"
name: "sdl_logmessage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_logmessage/"
description: "SDL_LogMessage – Log a message with the specified category and priority."
---

<p>SDL_LogMessage – Log a message with the specified category and priority.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
void SDL_LogMessage(int category,
                SDL_LogPriority priority,
                const char *fmt, ...);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>category</i></dt> 
<dd>the category of the message.</dd> 
<dt><i>priority</i></dt> 
<dd>the priority of the message.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf() style message format string.</dd> 
<dt><i>...</i></dt> 
<dd>additional parameters matching % tokens in the <b>fmt</b> string, if any.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Log</b>(3), <b>SDL_LogCritical</b>(3), <b>SDL_LogDebug</b>(3), <b>SDL_LogError</b>(3), <b>SDL_LogInfo</b>(3), <b>SDL_LogMessageV</b>(3), <b>SDL_LogTrace</b>(3), <b>SDL_LogVerbose</b>(3), <b>SDL_LogWarn</b>(3)</p>
