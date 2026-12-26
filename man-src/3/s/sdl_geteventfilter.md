---
title: "sdl_geteventfilter(3)"
name: "sdl_geteventfilter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_geteventfilter/"
description: "SDL_GetEventFilter – Query the current event filter."
---

<p>SDL_GetEventFilter – Query the current event filter.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
bool SDL_GetEventFilter(SDL_EventFilter *filter, void **userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be used to &quot;chain&quot; filters, by saving the existing filter before replacing it with a function that will call that saved filter.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>filter</i></dt> 
<dd>the current callback function will be stored here.</dd> 
<dt><i>userdata</i></dt> 
<dd>the pointer that is passed to the current event filter will be stored here.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false if there is no event filter set.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_seteventfilter/">SDL_SetEventFilter</a></b>(3)</p>
