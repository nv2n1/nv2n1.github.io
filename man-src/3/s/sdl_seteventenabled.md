---
title: "SDL_SetEventEnabled(3)"
name: "sdl_seteventenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_seteventenabled/"
description: "SDL_SetEventEnabled – Set the state of processing events by type."
---

<p>SDL_SetEventEnabled – Set the state of processing events by type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
void SDL_SetEventEnabled(Uint32 type, bool enabled);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of event; see <b>SDL_EventType</b> for details.</dd> 
<dt><i>enabled</i></dt> 
<dd>whether to process the event or not.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EventEnabled</b>(3)</p>
