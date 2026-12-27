---
title: "SDL_RegisterEvents(3)"
name: "sdl_registerevents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_registerevents/"
description: "SDL_RegisterEvents – Allocate a set of user-defined events, and return the beginning event number for that set of events."
---

<p>SDL_RegisterEvents – Allocate a set of user-defined events, and return the beginning event number for that set of events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
Uint32 SDL_RegisterEvents(int numevents);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>numevents</i></dt> 
<dd>the number of events to be allocated.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the beginning event number, or 0 if numevents is invalid or if there are not enough user-defined events left.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_pushevent/">SDL_PushEvent</a></b>(3)</p>
