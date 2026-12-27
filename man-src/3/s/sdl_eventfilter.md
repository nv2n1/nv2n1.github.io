---
title: "SDL_EventFilter(3)"
name: "sdl_eventfilter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_eventfilter/"
description: "SDL_EventFilter – A function pointer used for callbacks that watch the event queue."
---

<p>SDL_EventFilter – A function pointer used for callbacks that watch the event queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef bool (SDLCALL *SDL_EventFilter)(void *userdata, SDL_Event *event);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>what was passed as <b>userdata</b> to <b>SDL_SetEventFilter</b>() or <b>SDL_AddEventWatch</b>, etc.</dd> 
<dt><i>event</i></dt> 
<dd>the event that triggered the callback.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true to permit event to be added to the queue, and false to disallow it. When used with <b>SDL_AddEventWatch</b>, the return value is ignored.</p>
 <h2>THREAD SAFETY</h2>
<p>SDL may call this callback at any time from any thread; the application is responsible for locking resources the callback touches that need to be protected.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_seteventfilter/">SDL_SetEventFilter</a></b>(3), <b>SDL_AddEventWatch</b>(3)</p>
