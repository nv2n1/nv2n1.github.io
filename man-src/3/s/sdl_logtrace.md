---
title: "SDL_LogTrace(3)"
name: "sdl_logtrace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_logtrace/"
description: "SDL_LogTrace – Log a message with SDL_LOG_PRIORITY_TRACE."
---

<p>SDL_LogTrace – Log a message with <b>SDL_LOG_PRIORITY_TRACE</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
void SDL_LogTrace(int category, const char *fmt, ...);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>category</i></dt> 
<dd>the category of the message.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf() style message format string.</dd> 
<dt><i>...</i></dt> 
<dd>additional parameters matching % tokens in the <b>fmt</b> string, if any.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Log</b>(3), <b>SDL_LogCritical</b>(3), <b>SDL_LogDebug</b>(3), <b>SDL_LogError</b>(3), <b>SDL_LogInfo</b>(3), <b>SDL_LogMessage</b>(3), <b>SDL_LogMessageV</b>(3), <b>SDL_LogVerbose</b>(3), <b>SDL_LogWarn</b>(3)</p>
