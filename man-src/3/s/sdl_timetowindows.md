---
title: "SDL_TimeToWindows(3)"
name: "sdl_timetowindows"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_timetowindows/"
description: "SDL_TimeToWindows – Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601)."
---

<p>SDL_TimeToWindows – Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
void SDL_TimeToWindows(SDL_Time ticks, Uint32 *dwLowDateTime, Uint32 *dwHighDateTime);</code></pre><h2>DESCRIPTION</h2>
<p>This function fills in the two 32-bit values of the FILETIME structure.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>ticks</i></dt> 
<dd>the time to convert.</dd> 
<dt><i>dwLowDateTime</i></dt> 
<dd>a pointer filled in with the low portion of the Windows FILETIME value.</dd> 
<dt><i>dwHighDateTime</i></dt> 
<dd>a pointer filled in with the high portion of the Windows FILETIME value.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
