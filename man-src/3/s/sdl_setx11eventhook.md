---
title: "SDL_SetX11EventHook(3)"
name: "sdl_setx11eventhook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setx11eventhook/"
description: "SDL_SetX11EventHook – Set a callback for every X11 event."
---

<p>SDL_SetX11EventHook – Set a callback for every X11 event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
void SDL_SetX11EventHook(SDL_X11EventHook callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The callback may modify the event, and should return true if the event should continue to be processed, or false to prevent further processing.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>the <b>SDL_X11EventHook</b> function to call.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer to pass to every iteration of <b>callback</b>.  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
