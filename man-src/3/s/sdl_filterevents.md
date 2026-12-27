---
title: "SDL_FilterEvents(3)"
name: "sdl_filterevents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_filterevents/"
description: "SDL_FilterEvents – Run a specific filter function on the current event queue, removing any events for which the filter returns false."
---

<p>SDL_FilterEvents – Run a specific filter function on the current event queue, removing any events for which the filter returns false.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
void SDL_FilterEvents(SDL_EventFilter filter, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>See <b>SDL_SetEventFilter</b>() for more information. Unlike <b>SDL_SetEventFilter</b>(), this function does not change the filter permanently, it only uses the supplied filter until this function returns.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>filter</i></dt> 
<dd>the <b>SDL_EventFilter</b> function to call when an event happens.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>filter</b>.  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_geteventfilter/">SDL_GetEventFilter</a></b>(3), <b><a href="/docs/linux/man/3-sdl_seteventfilter/">SDL_SetEventFilter</a></b>(3)</p>
