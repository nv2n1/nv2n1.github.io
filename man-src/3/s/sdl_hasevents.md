---
title: "SDL_HasEvents(3)"
name: "sdl_hasevents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasevents/"
description: "SDL_HasEvents – Check for the existence of certain event types in the event queue."
---

<p>SDL_HasEvents – Check for the existence of certain event types in the event queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
bool SDL_HasEvents(Uint32 minType, Uint32 maxType);</code></pre><h2>DESCRIPTION</h2>
<p>If you need to check for a single event type, use <b>SDL_HasEvent</b>() instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>minType</i></dt> 
<dd>the low end of event type to be queried, inclusive; see <b>SDL_EventType</b> for details.</dd> 
<dt><i>maxType</i></dt> 
<dd>the high end of event type to be queried, inclusive; see <b>SDL_EventType</b> for details.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if events with type &gt;= <b>minType</b> and &lt;= <b>maxType</b> are present, or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasEvents</b>(3)</p>
