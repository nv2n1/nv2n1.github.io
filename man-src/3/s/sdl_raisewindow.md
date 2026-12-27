---
title: "SDL_RaiseWindow(3)"
name: "sdl_raisewindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_raisewindow/"
description: "SDL_RaiseWindow – Request that a window be raised above other windows and gain the input focus."
---

<p>SDL_RaiseWindow – Request that a window be raised above other windows and gain the input focus.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_RaiseWindow(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>The result of this request is subject to desktop window manager policy, particularly if raising the requested window would result in stealing focus from another application. If the window is successfully raised and gains input focus, an <b>SDL_EVENT_WINDOW_FOCUS_GAINED</b> event will be emitted, and the window will have the <b>SDL_WINDOW_INPUT_FOCUS</b> flag set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to raise.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
