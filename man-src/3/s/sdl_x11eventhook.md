---
title: "SDL_X11EventHook(3)"
name: "sdl_x11eventhook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_x11eventhook/"
description: "SDL_X11EventHook – A callback to be used with SDL_SetX11EventHook."
---

<p>SDL_X11EventHook – A callback to be used with <b>SDL_SetX11EventHook</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
typedef bool (SDLCALL *SDL_X11EventHook)(void *userdata, XEvent *xevent);</code></pre><h2>DESCRIPTION</h2>
<p>This callback may modify the event, and should return true if the event should continue to be processed, or false to prevent further processing.</p>
<p>As this is processing an event directly from the X11 event loop, this callback should do the minimum required work and return quickly.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>the app-defined pointer provided to <b>SDL_SetX11EventHook</b>.  </dd> 
<dt><i>xevent</i></dt> 
<dd>a pointer to an Xlib XEvent union to process.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true to let event continue on, false to drop it.</p>
 <h2>THREAD SAFETY</h2>
<p>This may only be called (by SDL) from the thread handling the X11 event loop.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetX11EventHook</b>(3)</p>
