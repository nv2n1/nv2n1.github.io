---
title: "SDL_SetWindowSize(3)"
name: "sdl_setwindowsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowsize/"
description: "SDL_SetWindowSize – Request that the size of a window's client area be set."
---

<p>SDL_SetWindowSize – Request that the size of a window's client area be set.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowSize(SDL_Window *window, int w, int h);</code></pre><h2>DESCRIPTION</h2>
<p>If the window is in a fullscreen or maximized state, this request has no effect.</p>
<p>To change the exclusive fullscreen mode of a window, use <b>SDL_SetWindowFullscreenMode</b>().</p>
<p>On some windowing systems, this request is asynchronous and the new window size may not have have been applied immediately upon the return of this function. If an immediate change is required, call <b>SDL_SyncWindow</b>() to block until the changes have taken effect.</p>
<p>When the window size changes, an <b>SDL_EVENT_WINDOW_RESIZED</b> event will be emitted with the new window dimensions. Note that the new dimensions may not match the exact size requested, as some windowing systems can restrict the window size in certain scenarios (e.g. constraining the size of the content area to remain within the usable desktop bounds). Additionally, as this is just a request, it can be denied by the windowing system.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd> 
<dt><i>w</i></dt> 
<dd>the width of the window, must be &gt; 0.</dd> 
<dt><i>h</i></dt> 
<dd>the height of the window, must be &gt; 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowSize</b>(3), <b>SDL_SetWindowFullscreenMode</b>(3), <b>SDL_SyncWindow</b>(3)</p>
