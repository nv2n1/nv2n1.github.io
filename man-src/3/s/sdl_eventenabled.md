---
title: "SDL_EventEnabled(3)"
name: "sdl_eventenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_eventenabled/"
description: "SDL_EventEnabled – Query the state of processing events by type."
---

<p>SDL_EventEnabled – Query the state of processing events by type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
bool SDL_EventEnabled(Uint32 type);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of event; see <b>SDL_EventType</b> for details.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the event is being processed, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetEventEnabled</b>(3)</p>
