---
title: "sdl_waitevent(3)"
name: "sdl_waitevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitevent/"
description: "SDL_WaitEvent – Wait indefinitely for the next available event."
---

<p>SDL_WaitEvent – Wait indefinitely for the next available event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
bool SDL_WaitEvent(SDL_Event *event);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>event</b> is not NULL, the next event is removed from the queue and stored in the <b>SDL_Event</b> structure pointed to by <b>event</b>.</p>
<p>As this function may implicitly call <b>SDL_PumpEvents</b>(), you can only call this function in the thread that initialized the video subsystem.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>the <b>SDL_Event</b> structure to be filled in with the next event from the queue, or NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false if there was an error while waiting for events; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_pollevent/">SDL_PollEvent</a></b>(3), <b><a href="/docs/linux/man/3-sdl_pushevent/">SDL_PushEvent</a></b>(3), <b>SDL_WaitEventTimeout</b>(3)</p>
