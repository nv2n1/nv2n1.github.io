---
title: "SDL_TimeFromWindows(3)"
name: "sdl_timefromwindows"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_timefromwindows/"
description: "SDL_TimeFromWindows – Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time."
---

<p>SDL_TimeFromWindows – Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
SDL_Time SDL_TimeFromWindows(Uint32 dwLowDateTime, Uint32 dwHighDateTime);</code></pre><h2>DESCRIPTION</h2>
<p>This function takes the two 32-bit values of the FILETIME structure as parameters.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dwLowDateTime</i></dt> 
<dd>the low portion of the Windows FILETIME value.</dd> 
<dt><i>dwHighDateTime</i></dt> 
<dd>the high portion of the Windows FILETIME value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the converted SDL time.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
