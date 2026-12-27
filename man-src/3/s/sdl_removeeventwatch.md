---
title: "SDL_RemoveEventWatch(3)"
name: "sdl_removeeventwatch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_removeeventwatch/"
description: "SDL_RemoveEventWatch – Remove an event watch callback added with SDL_AddEventWatch()."
---

<p>SDL_RemoveEventWatch – Remove an event watch callback added with <b>SDL_AddEventWatch</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
void SDL_RemoveEventWatch(SDL_EventFilter filter, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This function takes the same input as <b>SDL_AddEventWatch</b>() to identify and delete the corresponding callback.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>filter</i></dt> 
<dd>the function originally passed to <b>SDL_AddEventWatch</b>().  </dd> 
<dt><i>userdata</i></dt> 
<dd>the pointer originally passed to <b>SDL_AddEventWatch</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddEventWatch</b>(3)</p>
