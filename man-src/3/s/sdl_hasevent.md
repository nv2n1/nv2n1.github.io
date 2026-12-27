---
title: "SDL_HasEvent(3)"
name: "sdl_hasevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasevent/"
description: "SDL_HasEvent – Check for the existence of a certain event type in the event queue."
---

<p>SDL_HasEvent – Check for the existence of a certain event type in the event queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
bool SDL_HasEvent(Uint32 type);</code></pre><h2>DESCRIPTION</h2>
<p>If you need to check for a range of event types, use <b>SDL_HasEvents</b>() instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of event to be queried; see <b>SDL_EventType</b> for details.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if events matching <b>type</b> are present, or false if events matching <b>type</b> are not present.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasEvents</b>(3)</p>
